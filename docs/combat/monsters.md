# Quái vật (Monsters)

> Dữ liệu: Melvor Idle II 0.11.8-alpha · Steam build 27079290. Chỉ số do wiki tính sẵn, ở trạng thái gốc.

Tổng **192** quái, sắp theo combat level. HP = 10 × Hitpoints level. Max hit chỉ là mức cơ bản (trước combat triangle, effect, special attack). Protection/Power là rating, không phải % giảm sát thương cố định. Tiền rơi/guaranteed drop chưa tính loot modifier. 13 quái không có location nào trong build này.

**Giới hạn của dữ liệu:**
- Base stats are not a prediction of damage against a specific player. Combat triangle, active effects, specials, area modifiers and target defenses can change observed damage.
- Protection is a rating, never a fixed damage-reduction percentage. Resistance is attacker-power dependent and capped before triangle modifiers.
- Locations reflect explicit CombatArea and Dungeon references. Empty locations mean no such reference exists in this build.
- Guaranteed drops and currency ranges are definition-level rewards before player loot modifiers; dungeon completion rewards are not enemy drops.
- Full skill/max-hit formulas were verified against decompiled original implementation; reflection checks cover arithmetic helper methods, not full live combat simulation.

## Bảng tổng hợp

| Quái | Lv | HP | Tốc độ | Style/stance: max hit | Damage type | Element | Armour / Ward | Power / Protection | Tiền rơi | Nơi xuất hiện |
|---|---|---|---|---|---|---|---|---|---|---|
| [Archery Target](#archery-target) | 1 | 10 | 6s | Ranged/Long-Range: 3 | Normal | Neutral | 0 / 0 | 56 / 1 | – | [Act 1 - Pointy Preparation](areas.md#act-1-pointy-preparation) (area) |
| [Golbin](#golbin) | 1 | 20 | 2.4s | Melee/Stab: 8 | Normal | Neutral | 0 / 0 | 63 / 1 | 10–40 Gold Pieces | [Golbin Forest](areas.md#golbin-forest) (area), [Hobgolbin Camp](dungeons.md#hobgolbin-camp) (dungeon) |
| [Golbin Scout](#golbin-scout) | 1 | 20 | 2.6s | Ranged/Accurate: 10 | Normal | Neutral | 0 / 0 | 83 / 1 | 10–40 Gold Pieces | [Golbin Forest](areas.md#golbin-forest) (area) |
| [Mind Golbin](#mind-golbin) | 2 | 20 | 2.8s | Magic/Empowered: 12 | Normal | Earth | 0 / 0 | 104 / 2 | 10–40 Gold Pieces | [Golbin Forest](areas.md#golbin-forest) (area), [Hobgolbin Camp](dungeons.md#hobgolbin-camp) (dungeon) |
| [Golbin Ambusher](#golbin-ambusher) | 4 | 40 | 2.1s | Melee/Stab: 14 | Normal | Neutral | 0 / 0 | 164 / 3 | 13–50 Gold Pieces | [Golbin Forest](areas.md#golbin-forest) (area) |
| [Evil Plant](#evil-plant) | 5 | 40 | 2.4s | Ranged/Long-Range: 12 | Normal | Neutral | 0 / 0 | 173 / 3 | 13–50 Gold Pieces | [Corrupted Farmlands](areas.md#corrupted-farmlands) (area) |
| [Giant Chicken](#giant-chicken) | 7 | 50 | 2.9s | Melee/Crush: 18 | Normal | Neutral | 0 / 0 | 232 / 4 | 14–55 Gold Pieces | [Corrupted Farmlands](areas.md#corrupted-farmlands) (area) |
| [Enraged Boar](#enraged-boar) | 8 | 120 | 3s | Melee/Stab: 52 | Normal | Neutral | 0 / 0 | 261 / 8 | – | [Act 1 - Boarish Bonfire](areas.md#act-1-boarish-bonfire) (area) |
| [Magic Cow](#magic-cow) | 9 | 60 | 2.6s | Magic/Focused: 24 | Normal | Air | 0 / 0 | 283 / 5 | 15–60 Gold Pieces | [Corrupted Farmlands](areas.md#corrupted-farmlands) (area), [Harvest Farm](dungeons.md#harvest-farm) (dungeon) |
| [Green Slime](#green-slime) | 12 | 50 | 2.2s | Melee/Block: 29 | Normal | Earth | 0 / 0 | 376 / 23 | 29–119 Gold Pieces | [Slime Forest](areas.md#slime-forest) (area) |
| [Hobgolbin](#hobgolbin) | 12 | 70 | 3.1s | Melee/Crush: 26 | Normal | Neutral | 0 / 0 | 367 / 23 | 17–65 Gold Pieces | [Golbin Forest](areas.md#golbin-forest) (area), [Hobgolbin Camp](dungeons.md#hobgolbin-camp) (dungeon) |
| [Red Slime](#red-slime) | 14 | 60 | 2.2s | Ranged/Long-Range: 34 | Normal | Fire | 0 / 0 | 427 / 27 | 31–126 Gold Pieces | [Slime Forest](areas.md#slime-forest) (area) |
| [Ghelbak, the Hob Chief](#ghelbak-the-hob-chief) | 15 | 160 | 3.1s | Melee/Crush: 38 | Normal | Neutral | 0 / 0 | 461 / 194 | – | [Hobgolbin Camp](dungeons.md#hobgolbin-camp) (dungeon) |
| [Scarecrow](#scarecrow) | 15 | 80 | 2.6s | Melee/Slash: 36 | Normal | Neutral | 0 / 0 | 452 / 29 | 18–70 Gold Pieces | [Corrupted Farmlands](areas.md#corrupted-farmlands) (area) |
| [Blue Slime](#blue-slime) | 16 | 70 | 2.2s | Magic/Focused: 38 | Normal | Water | 0 / 0 | 482 / 31 | 32–132 Gold Pieces | [Slime Forest](areas.md#slime-forest) (area) |
| [Jack O Lantern](#jack-o-lantern) | 21 | 130 | 2.8s | Magic/Empowered: 70 | Normal | Fire | 0 / 0 | 626 / 49 | 24–95 Gold Pieces | [Corrupted Farmlands](areas.md#corrupted-farmlands) (area), [Harvest Farm](dungeons.md#harvest-farm) (dungeon) |
| [Black Slime](#black-slime) | 22 | 100 | 2.2s | Ranged/Powerful: 87 | Normal | Air | 0 / 0 | 660 / 51 | 36–151 Gold Pieces | [Slime Forest](areas.md#slime-forest) (area) |
| [Bee](#bee) | 23 | 140 | 1.4s | Ranged/Long-Range: 85 | Normal | Air | 0 / 0 | 681 / 54 | 42–177 Gold Pieces | [Stinging Nest](areas.md#stinging-nest) (area) |
| [Undead Farmer](#undead-farmer) | 23 | 150 | 2.6s | Melee/Stab: 59 | Normal | Neutral | 0 / 0 | 686 / 38 | – | [Harvest Farm](dungeons.md#harvest-farm) (dungeon) |
| [Grumpy Golem](#grumpy-golem) | 25 | 250 | 3.3s | Melee/Crush: 108 | Normal | Neutral | 30 / 0 | 740 / 69 | – | [Act 1 - Rocky Rumble](areas.md#act-1-rocky-rumble) (area) |
| [Mangrove Strider](#mangrove-strider) | 26 | 100 | 2s | Melee/Stab: 79 | Normal | Water | 0 / 0 | 775 / 61 | 20–80 Gold Pieces | [Green Mangroves](areas.md#green-mangroves) (area) |
| [Morgis, the Grave Corruptor](#morgis-the-grave-corruptor) | 26 | 300 | 2.8s | Magic/Empowered: 98 | Normal | Fire | 0 / 0 | 756 / 328 | – | [Harvest Farm](dungeons.md#harvest-farm) (dungeon) |
| [Giant Bee](#giant-bee) | 27 | 190 | 1.6s | Ranged/Accurate: 107 | Normal | Air | 0 / 0 | 811 / 78 | 49–209 Gold Pieces | [Stinging Nest](areas.md#stinging-nest) (area) |
| [Bog Bloomer](#bog-bloomer) | 28 | 180 | 2.8s | Magic/Focused: 107 | Normal | Air | 0 / 0 | 839 / 65 | 31–120 Gold Pieces | [Toxic Bog](areas.md#toxic-bog) (area) |
| [Rainbow Slime](#rainbow-slime) | 28 | 140 | 2.2s | Magic/Focused: 104 | Normal | Water | 0 / 0 | 839 / 65 | 42–177 Gold Pieces | [Slime Forest](areas.md#slime-forest) (area) |
| [Bug Swarm](#bug-swarm) | 32 | 120 | 2.2s | Ranged/Accurate: 99 | Normal | Neutral | 0 / 0 | 949 / 74 | 23–90 Gold Pieces | [Green Mangroves](areas.md#green-mangroves) (area) |
| [Giant Hornet](#giant-hornet) | 33 | 230 | 1.7s | Ranged/Powerful: 131 | Normal | Air | 0 / 0 | 956 / 91 | 55–235 Gold Pieces | [Stinging Nest](areas.md#stinging-nest) (area) |
| [Angry Stonehopper](#angry-stonehopper) | 35 | 250 | 2.8s | Melee/Crush: 135 | Normal | Neutral | 0 / 0 | 1,020 / 96 | – | [Stonehopper Cave](dungeons.md#stonehopper-cave) (dungeon) |
| [Tainted Treant](#tainted-treant) | 35 | 820 | 3.3s | Magic/Focused: 179 | Normal | Air | 60 / 0 | 1,024 / 437 | – | [Act 1 - Tree Trimming](areas.md#act-1-tree-trimming) (area) |
| [Carrion Crow](#carrion-crow) | 36 | 240 | 2.6s | Ranged/Long-Range: 137 | Normal | Neutral | 0 / 0 | 1,038 / 96 | 39–150 Gold Pieces | [Toxic Bog](areas.md#toxic-bog) (area) |
| [Creeper Vines](#creeper-vines) | 36 | 140 | 2.6s | Magic/Focused: 122 | Normal | Earth | 0 / 0 | 1,059 / 83 | 26–100 Gold Pieces | [Green Mangroves](areas.md#green-mangroves) (area) |
| [Murkwood Spider](#murkwood-spider) | 36 | 250 | 2.6s | Melee/Stab: 111 | Normal | Air | 0 / 0 | 1,063 / 99 | 40–155 Gold Pieces | [Murkwoods](areas.md#murkwoods) (area), [Murkwood Lair](dungeons.md#murkwood-lair) (dungeon) |
| [Treant](#treant) | 36 | 250 | 3.1s | Ranged/Powerful: 94 | Normal | Earth | 55 / 0 | 1,059 / 99 | 40–155 Gold Pieces | [Misty Thicket](areas.md#misty-thicket) (area) |
| [Angry Wasp](#angry-wasp) | 38 | 270 | 1.8s | Melee/Stab: 147 | Normal | Air | 0 / 0 | 1,095 / 104 | 60–260 Gold Pieces | [Stinging Nest](areas.md#stinging-nest) (area) |
| [Ringleader](#ringleader) | 39 | 2,360 | 3.1s | Melee/Crush: 192 | Normal | Neutral | 0 / 0 | 1,139 / 486 | – | [Act 1 - In the Thick of It](areas.md#act-1-in-the-thick-of-it) (area) |
| [Dancing Cactus](#dancing-cactus) | 40 | 1,550 | 1.7s | Ranged/Accurate: 203 | Normal | Neutral | 0 / 0 | 1,168 / 498 | – | [Path to Melvor](areas.md#path-to-melvor) (area) |
| [Mangrove Caterpillar](#mangrove-caterpillar) | 40 | 230 | 2.8s | Melee/Block: 151 | Normal | Air | 0 / 0 | 1,173 / 110 | 37–145 Gold Pieces | [Green Mangroves](areas.md#green-mangroves) (area) |
| [Silkback Scarab](#silkback-scarab) | 40 | 300 | 3.1s | Melee/Block: 189 | Normal | Neutral | 0 / 0 | 1,164 / 127 | 54–224 Gold Pieces | [Act 2 - The Path to Melvor](areas.md#act-2-the-path-to-melvor) (area), [Silted Oasis](areas.md#silted-oasis) (area) |
| [Will O Wisp](#will-o-wisp) | 41 | 300 | 2.6s | Magic/Focused: 133 | Normal | Fire | 0 / 10 | 1,203 / 131 | 46–180 Gold Pieces | [Misty Thicket](areas.md#misty-thicket) (area) |
| [Mature Stonehopper](#mature-stonehopper) | 42 | 900 | 2.8s | Melee/Crush: 209 | Normal | Neutral | 0 / 0 | 1,223 / 245 | – | [Stonehopper Cave](dungeons.md#stonehopper-cave) (dungeon) |
| [Siltspinner](#siltspinner) | 42 | 320 | 2.8s | Ranged/Accurate: 212 | Normal | Neutral | 0 / 0 | 1,223 / 134 | 57–237 Gold Pieces | [Act 2 - The Path to Melvor](areas.md#act-2-the-path-to-melvor) (area), [Silted Oasis](areas.md#silted-oasis) (area) |
| [Toxic Razorfish](#toxic-razorfish) | 42 | 300 | 2.4s | Melee/Slash: 176 | Normal | Water | 0 / 0 | 1,207 / 131 | 46–180 Gold Pieces | [Toxic Bog](areas.md#toxic-bog) (area) |
| [Toxic Sludge](#toxic-sludge) | 42 | 270 | 2.8s | Magic/Focused: 139 | Normal | Water | 0 / 0 | 1,224 / 121 | – | [Venom Pit](dungeons.md#venom-pit) (dungeon) |
| [Venomous Viper](#venomous-viper) | 42 | 260 | 2.6s | Ranged/Accurate: 138 | Normal | Neutral | 0 / 0 | 1,217 / 118 | – | [Venom Pit](dungeons.md#venom-pit) (dungeon) |
| [Murkwood Trapper](#murkwood-trapper) | 43 | 320 | 2.6s | Melee/Stab: 127 | Normal | Air | 0 / 0 | 1,232 / 134 | 49–190 Gold Pieces | [Murkwoods](areas.md#murkwoods) (area) |
| [Poisonous Serpent](#poisonous-serpent) | 43 | 300 | 2.6s | Ranged/Accurate: 150 | Normal | Neutral | 0 / 0 | 1,258 / 143 | – | [Venom Pit](dungeons.md#venom-pit) (dungeon) |
| [Royal Bee](#royal-bee) | 43 | 330 | 1.9s | Magic/Empowered: 181 | Normal | Air | 0 / 0 | 1,258 / 137 | 69–299 Gold Pieces | [Stinging Nest](areas.md#stinging-nest) (area) |
| [Kythiss, the Venom Queen](#kythiss-the-venom-queen) | 44 | 820 | 2.8s | Ranged/Accurate: 191 | Normal | Neutral | 0 / 0 | 1,285 / 558 | – | [Venom Pit](dungeons.md#venom-pit) (dungeon) |
| [Drake](#drake) | 45 | 530 | 2.5s | Ranged/Powerful: 191 | Normal | Fire | 0 / 0 | 1,299 / 183 | 76–295 Gold Pieces | [Dragon's Pass](areas.md#dragon-s-pass) (area) |
| [Mangrove Mantis](#mangrove-mantis) | 45 | 280 | 2.6s | Melee/Slash: 179 | Normal | Earth | 0 / 0 | 1,301 / 121 | 44–170 Gold Pieces | [Green Mangroves](areas.md#green-mangroves) (area) |
| [Sea Griffin](#sea-griffin) | 45 | 360 | 2.7s | Ranged/Powerful: 225 | Normal | Air | 0 / 0 | 1,299 / 143 | 63–263 Gold Pieces | [Act 2 - The Big City](areas.md#act-2-the-big-city) (area), [Sea Cliffside](areas.md#sea-cliffside) (area) |
| [Sentinel Minion](#sentinel-minion) | 45 | 500 | 3s | Melee/Block: 217 | Normal | Neutral | 0 / 0 | 1,290 / 183 | – | [Abyssal Vault](dungeons.md#abyssal-vault) (dungeon) |
| [Sentinel Minion](#sentinel-minion) | 45 | 500 | 3s | Ranged/Long-Range: 225 | Normal | Neutral | 0 / 0 | 1,299 / 183 | – | [Abyssal Vault](dungeons.md#abyssal-vault) (dungeon) |
| [Sentinel Minion](#sentinel-minion) | 45 | 500 | 3s | Magic/Focused: 241 | Normal | Air | 0 / 0 | 1,299 / 183 | – | [Abyssal Vault](dungeons.md#abyssal-vault) (dungeon) |
| [Spitterfish](#spitterfish) | 45 | 250 | 2.3s | Ranged/Accurate: 204 | Normal | Water | 0 / 7 | 1,299 / 123 | 40–155 Gold Pieces | [Crescent Lake](areas.md#crescent-lake) (area) |
| [Toxic Moth](#toxic-moth) | 45 | 350 | 2.8s | Magic/Focused: 151 | Normal | Air | 0 / 0 | 1,292 / 140 | 53–205 Gold Pieces | [Toxic Bog](areas.md#toxic-bog) (area) |
| [Oak Treant](#oak-treant) | 46 | 360 | 3.1s | Melee/Block: 133 | Normal | Earth | 65 / 0 | 1,335 / 143 | 54–210 Gold Pieces | [Misty Thicket](areas.md#misty-thicket) (area) |
| [Murkwood Spinner](#murkwood-spinner) | 47 | 380 | 2.6s | Ranged/Long-Range: 138 | Normal | Air | 0 / 0 | 1,368 / 170 | 57–220 Gold Pieces | [Murkwoods](areas.md#murkwoods) (area), [Murkwood Lair](dungeons.md#murkwood-lair) (dungeon) |
| [Silt Scuttler](#silt-scuttler) | 47 | 380 | 3.2s | Melee/Block: 223 | Normal | Neutral | 0 / 0 | 1,358 / 170 | 66–276 Gold Pieces | [Silted Oasis](areas.md#silted-oasis) (area) |
| [Sailfish](#sailfish) | 48 | 280 | 2.3s | Melee/Slash: 206 | Normal | Water | 0 / 8 | 1,393 / 131 | 44–170 Gold Pieces | [Crescent Lake](areas.md#crescent-lake) (area) |
| [Arcane Sentinel](#arcane-sentinel) | 50 | 1,100 | 3s | Magic/Focused: 172 | Normal | Air | 0 / 20 | 1,443 / 619 | – | [Abyssal Vault](dungeons.md#abyssal-vault) (dungeon) |
| [Plaguewing](#plaguewing) | 50 | 420 | 2.4s | Ranged/Accurate: 199 | Normal | Neutral | 0 / 0 | 1,436 / 177 | 62–240 Gold Pieces | [Toxic Bog](areas.md#toxic-bog) (area) |
| [Spirit Stag](#spirit-stag) | 50 | 370 | 2.7s | Melee/Stab: 172 | Normal | Neutral | 0 / 10 | 1,436 / 156 | 62–240 Gold Pieces | [Misty Thicket](areas.md#misty-thicket) (area) |
| [Wolf](#wolf) | 50 | 360 | 2.4s | Melee/Slash: 159 | Normal | Neutral | 0 / 0 | 1,436 / 156 | 54–210 Gold Pieces | [Towering Divide](areas.md#towering-divide) (area) |
| [Nightfang Fish](#nightfang-fish) | 51 | 330 | 2.4s | Melee/Stab: 243 | Normal | Water | 0 / 9 | 1,477 / 162 | 50–195 Gold Pieces | [Crescent Lake](areas.md#crescent-lake) (area) |
| [Wyvern](#wyvern) | 51 | 650 | 2.6s | Melee/Crush: 188 | Normal | Neutral | 0 / 0 | 1,457 / 233 | 92–355 Gold Pieces | [Dragon's Pass](areas.md#dragon-s-pass) (area) |
| [Harpy](#harpy) | 52 | 450 | 2.2s | Ranged/Long-Range: 194 | Normal | Neutral | 0 / 0 | 1,491 / 184 | 66–255 Gold Pieces | [Towering Divide](areas.md#towering-divide) (area) |
| [Silt Mosquito](#silt-mosquito) | 52 | 280 | 2.2s | Ranged/Accurate: 253 | Normal | Neutral | 0 / 0 | 1,484 / 142 | 52–212 Gold Pieces | [Silted Oasis](areas.md#silted-oasis) (area) |
| [Murkwood Broodlings](#murkwood-broodlings) | 53 | 460 | 2.4s | Melee/Stab: 176 | Normal | Air | 0 / 0 | 1,521 / 188 | 67–260 Gold Pieces | [Murkwoods](areas.md#murkwoods) (area) |
| [Sea Pelican](#sea-pelican) | 53 | 400 | 2.9s | Melee/Block: 276 | Normal | Neutral | 0 / 0 | 1,528 / 191 | 75–320 Gold Pieces | [Sea Cliffside](areas.md#sea-cliffside) (area) |
| [Culfish](#culfish) | 54 | 350 | 2.5s | Magic/Focused: 240 | Normal | Water | 0 / 10 | 1,553 / 171 | 53–205 Gold Pieces | [Crescent Lake](areas.md#crescent-lake) (area) |
| [Gas Ball](#gas-ball) | 54 | 200 | 2.3s | Magic/Empowered: 259 | Normal | Fire | 0 / 0 | 1,546 / 145 | 33–130 Gold Pieces | [Blackstone Basin](areas.md#blackstone-basin) (area), [Blackstone Gauntlet](dungeons.md#blackstone-gauntlet) (dungeon) |
| [Willow Treant](#willow-treant) | 54 | 480 | 3.1s | Magic/Focused: 185 | Normal | Earth | 75 / 0 | 1,546 / 214 | 70–270 Gold Pieces | [Misty Thicket](areas.md#misty-thicket) (area) |
| [Dire Wolf](#dire-wolf) | 55 | 470 | 2.4s | Melee/Slash: 225 | Normal | Neutral | 0 / 0 | 1,580 / 195 | 69–265 Gold Pieces | [Towering Divide](areas.md#towering-divide) (area) |
| [Green Dragon](#green-dragon) | 55 | 740 | 2.6s | Ranged/Powerful: 275 | Normal | Fire | 0 / 0 | 1,574 / 271 | 104–400 Gold Pieces | [Dragon's Pass](areas.md#dragon-s-pass) (area) |
| [Soulsmith Novice](#soulsmith-novice) | 55 | 1,350 | 2.8s | Magic/Focused: 293 | Normal | Water | 0 / 0 | 1,574 / 439 | – | [Act 2 - Unfortunate Teller](areas.md#act-2-unfortunate-teller) (area), [Act 2 - Starlit Sky](areas.md#act-2-starlit-sky) (area) |
| [Soulsmith Whelp](#soulsmith-whelp) | 55 | 750 | 2.4s | Melee/Slash: 263 | Normal | Neutral | 0 / 0 | 1,578 / 271 | – | [Act 2 - Unfortunate Teller](areas.md#act-2-unfortunate-teller) (area), [Act 2 - Starlit Sky](areas.md#act-2-starlit-sky) (area) |
| [Murkwood Weaver](#murkwood-weaver) | 56 | 510 | 2.8s | Magic/Empowered: 184 | Normal | Air | 0 / 0 | 1,615 / 222 | 74–285 Gold Pieces | [Murkwoods](areas.md#murkwoods) (area), [Murkwood Lair](dungeons.md#murkwood-lair) (dungeon) |
| [SeaGullwing](#sea-gullwing) | 56 | 480 | 2.5s | Ranged/Long-Range: 279 | Normal | Neutral | 0 / 0 | 1,608 / 226 | 80–340 Gold Pieces | [Sea Cliffside](areas.md#sea-cliffside) (area) |
| [Blighted Torfish](#blighted-torfish) | 57 | 390 | 2.8s | Melee/Block: 258 | Normal | Water | 0 / 12 | 1,647 / 205 | – | [Crescent Lake](areas.md#crescent-lake) (area) |
| [Baby Black Dragon](#baby-black-dragon) | 58 | 570 | 2.8s | Ranged/Powerful: 279 | Normal | Fire | 0 / 0 | 1,677 / 269 | – | [Black Dragon's Lair](dungeons.md#black-dragon-s-lair) (dungeon) |
| [Blackstone Roller](#blackstone-roller) | 58 | 520 | 2.5s | Melee/Block: 278 | Normal | Neutral | 80 / 0 | 1,665 / 230 | 75–290 Gold Pieces | [Blackstone Basin](areas.md#blackstone-basin) (area) |
| [Silt Mass](#silt-mass) | 58 | 800 | 3s | Magic/Focused: 305 | Normal | Water | 0 / 0 | 1,663 / 310 | 124–544 Gold Pieces | [Silted Oasis](areas.md#silted-oasis) (area) |
| [Ice Yeti](#ice-yeti) | 60 | 4,200 | 2.8s | Ranged/Powerful: 339 | Normal | Neutral | 0 / 0 | 1,732 / 741 | – | [Act 2 - Cold Plunge](areas.md#act-2-cold-plunge) (area) |
| [Sand Scorpion](#sand-scorpion) | 60 | 610 | 2.9s | Melee/Crush: 221 | Normal | Earth | 0 / 0 | 1,715 / 264 | 87–335 Gold Pieces | [Desert Plains](areas.md#desert-plains) (area) |
| [Stone Elemental](#stone-elemental) | 60 | 550 | 2.8s | Ranged/Powerful: 225 | Normal | Earth | 70 / 0 | 1,725 / 238 | 79–305 Gold Pieces | [Towering Divide](areas.md#towering-divide) (area) |
| [Stone Gargoyle](#stone-gargoyle) | 60 | 500 | 2.6s | Melee/Slash: 250 | Normal | Earth | 60 / 0 | 1,722 / 242 | 102–393 Gold Pieces | [Mausoleum](areas.md#mausoleum) (area) |
| [Spiky Slug](#spiky-slug) | 61 | 630 | 2.7s | Magic/Focused: 301 | Normal | Fire | 50 / 0 | 1,759 / 269 | 89–345 Gold Pieces | [Blackstone Basin](areas.md#blackstone-basin) (area) |
| [Phantasm Knight](#phantasm-knight) | 62 | 610 | 2.7s | Melee/Block: 309 | Normal | Water | 0 / 12 | 1,766 / 273 | 107–412 Gold Pieces | [Mausoleum](areas.md#mausoleum) (area) |
| [Phantasm Orb](#phantasm-orb) | 62 | 610 | 2.7s | Magic/Empowered: 308 | Normal | Water | 0 / 12 | 1,766 / 273 | 107–412 Gold Pieces | [Mausoleum](areas.md#mausoleum) (area) |
| [Phantasm Wraith](#phantasm-wraith) | 62 | 610 | 3.1s | Ranged/Accurate: 308 | Normal | Water | 0 / 12 | 1,766 / 273 | 107–412 Gold Pieces | [Mausoleum](areas.md#mausoleum) (area) |
| [Sea Pegasus](#sea-pegasus) | 62 | 600 | 3s | Magic/Empowered: 314 | Normal | Air | 0 / 0 | 1,787 / 277 | 80–340 Gold Pieces | [Sea Cliffside](areas.md#sea-cliffside) (area) |
| [Zuraxa, the Brood Mother](#zuraxa-the-brood-mother) | 62 | 1,100 | 2.7s | Melee/Stab: 251 | Normal | Air | 0 / 0 | 1,774 / 704 | – | [Murkwood Lair](dungeons.md#murkwood-lair) (dungeon) |
| [Sand Nomad](#sand-nomad) | 63 | 680 | 2.4s | Melee/Stab: 313 | Normal | Air | 0 / 0 | 1,809 / 304 | 96–370 Gold Pieces | [Desert Plains](areas.md#desert-plains) (area) |
| [Phantasm Guardian](#phantasm-guardian) | 64 | 640 | 2.7s | Magic/Focused: 316 | Normal | Water | 0 / 13 | 1,834 / 282 | 111–430 Gold Pieces | [Mausoleum](areas.md#mausoleum) (area) |
| [Savage Dire Wolf](#savage-dire-wolf) | 64 | 600 | 2.4s | Melee/Slash: 283 | Normal | Neutral | 0 / 0 | 1,834 / 282 | 85–330 Gold Pieces | [Towering Divide](areas.md#towering-divide) (area) |
| [Blue Dragon](#blue-dragon) | 65 | 850 | 2.6s | Ranged/Powerful: 330 | Normal | Fire | 0 / 0 | 1,848 / 347 | 118–455 Gold Pieces | [Dragon's Pass](areas.md#dragon-s-pass) (area) |
| [Sand Spitter](#sand-spitter) | 65 | 700 | 2.6s | Ranged/Accurate: 341 | Normal | Earth | 0 / 0 | 1,848 / 319 | 98–380 Gold Pieces | [Sea of Sand](areas.md#sea-of-sand) (area) |
| [Blackstone Shooter](#blackstone-shooter) | 66 | 690 | 2.6s | Ranged/Powerful: 321 | Normal | Fire | 90 / 0 | 1,889 / 319 | 97–375 Gold Pieces | [Blackstone Basin](areas.md#blackstone-basin) (area) |
| [Sand Nomad Trapper](#sand-nomad-trapper) | 66 | 740 | 2.6s | Ranged/Accurate: 321 | Normal | Earth | 0 / 0 | 1,889 / 319 | 104–400 Gold Pieces | [Desert Plains](areas.md#desert-plains) (area) |
| [Young Black Dragon](#young-black-dragon) | 66 | 730 | 2.8s | Ranged/Powerful: 368 | Normal | Fire | 0 / 0 | 1,876 / 338 | – | [Black Dragon's Lair](dungeons.md#black-dragon-s-lair) (dungeon) |
| [Magic Amalgamation](#magic-amalgamation) | 67 | 1,100 | 3s | Magic/Empowered: 295 | Normal | Earth | 0 / 0 | 1,931 / 446 | – | [Act 2 - The Sunken Tower](areas.md#act-2-the-sunken-tower) (area) |
| [Melee Amalgamation](#melee-amalgamation) | 67 | 1,150 | 3.2s | Melee/Slash: 309 | Normal | Neutral | 0 / 0 | 1,917 / 475 | – | [Act 2 - The Sunken Tower](areas.md#act-2-the-sunken-tower) (area) |
| [Ranged Amalgamation](#ranged-amalgamation) | 67 | 1,050 | 3s | Ranged/Powerful: 304 | Normal | Neutral | 0 / 0 | 1,931 / 446 | – | [Act 2 - The Sunken Tower](areas.md#act-2-the-sunken-tower) (area) |
| [Sand Mummy](#sand-mummy) | 68 | 790 | 3s | Melee/Slash: 356 | Normal | Neutral | 0 / 0 | 1,940 / 368 | 110–425 Gold Pieces | [Sea of Sand](areas.md#sea-of-sand) (area), [Shiftsand Ruins](dungeons.md#shiftsand-ruins) (dungeon) |
| [Talm](#talm) | 69 | 6,500 | 2.8s | Melee/Slash: 530 | Normal | Neutral | 0 / 0 | 1,977 / 850 | – | [Act 2 - The Sunken Tower](areas.md#act-2-the-sunken-tower) (area) |
| [Glowing Jellyfish](#glowing-jellyfish) | 70 | 800 | 3s | Magic/Focused: 301 | Normal | Water | 0 / 0 | 1,993 / 374 | 111–430 Gold Pieces | [Glowing Depths](areas.md#glowing-depths) (area) |
| [King Oyadazminis](#king-oyadazminis) | 70 | 10,000 | 3s | Melee/Slash: 381 | Normal | Neutral | 0 / 0 | 2,011 / 862 | – | – |
| [Sand Nomad Warrior](#sand-nomad-warrior) | 70 | 860 | 2.4s | Melee/Slash: 343 | Normal | Air | 0 / 0 | 2,004 / 399 | 119–460 Gold Pieces | [Desert Plains](areas.md#desert-plains) (area) |
| [Sea Drake](#sea-drake) | 70 | 1,220 | 2.6s | Melee/Slash: 343 | Normal | Water | 0 / 0 | 2,011 / 496 | 183–813 Gold Pieces | [Sea Cliffside](areas.md#sea-cliffside) (area) |
| [Blackstone Golem](#blackstone-golem) | 71 | 780 | 3.1s | Melee/Crush: 355 | Normal | Fire | 100 / 0 | 2,038 / 374 | 109–420 Gold Pieces | [Blackstone Basin](areas.md#blackstone-basin) (area), [Blackstone Gauntlet](dungeons.md#blackstone-gauntlet) (dungeon) |
| [Glowing Lurker](#glowing-lurker) | 71 | 830 | 2.7s | Melee/Block: 328 | Normal | Neutral | 0 / 0 | 2,018 / 379 | 115–445 Gold Pieces | [Glowing Depths](areas.md#glowing-depths) (area) |
| [Glowsquid](#glowsquid) | 72 | 880 | 2.8s | Magic/Focused: 304 | Normal | Water | 0 / 0 | 2,048 / 416 | 122–470 Gold Pieces | [Glowing Depths](areas.md#glowing-depths) (area), [Glowsquid Caverns](dungeons.md#glowsquid-caverns) (dungeon) |
| [Glowing Eel](#glowing-eel) | 73 | 930 | 2.6s | Melee/Crush: 334 | Normal | Neutral | 0 / 0 | 2,077 / 421 | 128–495 Gold Pieces | [Glowing Depths](areas.md#glowing-depths) (area) |
| [Hypnotic Glowsquid](#hypnotic-glowsquid) | 73 | 980 | 2.8s | Magic/Focused: 306 | Normal | Water | 0 / 0 | 2,082 / 453 | 135–520 Gold Pieces | [Glowing Depths](areas.md#glowing-depths) (area), [Glowsquid Caverns](dungeons.md#glowsquid-caverns) (dungeon) |
| [Sand Drake](#sand-drake) | 73 | 910 | 2.4s | Melee/Block: 390 | Normal | Earth | 0 / 0 | 2,077 / 421 | 126–485 Gold Pieces | [Sea of Sand](areas.md#sea-of-sand) (area) |
| [Disorientating Glowsquid](#disorientating-glowsquid) | 74 | 1,250 | 2.8s | Magic/Focused: 311 | Normal | Water | 0 / 0 | 2,116 / 556 | – | [Glowsquid Caverns](dungeons.md#glowsquid-caverns) (dungeon) |
| [Magmor, the Molten Behemoth](#magmor-the-molten-behemoth) | 74 | 2,000 | 3.6s | Melee/Crush: 363 | Normal | Fire | 110 / 0 | 2,107 / 886 | – | [Blackstone Gauntlet](dungeons.md#blackstone-gauntlet) (dungeon) |
| [Sand Nomad Mage](#sand-nomad-mage) | 74 | 990 | 2.8s | Magic/Empowered: 367 | Normal | Earth | 0 / 0 | 2,123 / 453 | 136–525 Gold Pieces | [Desert Plains](areas.md#desert-plains) (area) |
| [Mesmeris, the Slumbering Princess](#mesmeris-the-slumbering-princess) | 75 | 3,750 | 2.8s | Magic/Focused: 314 | Normal | Water | 0 / 0 | 2,151 / 923 | – | [Glowsquid Caverns](dungeons.md#glowsquid-caverns) (dungeon) |
| [Red Dragon](#red-dragon) | 75 | 1,300 | 2.6s | Ranged/Powerful: 379 | Normal | Fire | 0 / 0 | 2,137 / 563 | 176–680 Gold Pieces | [Dragon's Pass](areas.md#dragon-s-pass) (area) |
| [Wind Drifter](#wind-drifter) | 76 | 800 | 2.3s | Ranged/Long-Range: 345 | Normal | Air | 0 / 0 | 2,178 / 400 | 111–430 Gold Pieces | [Windy Plains](areas.md#windy-plains) (area) |
| [Sand Sentinel](#sand-sentinel) | 77 | 930 | 2.8s | Magic/Empowered: 403 | Normal | Earth | 0 / 15 | 2,192 / 444 | 114–440 Gold Pieces | [Sea of Sand](areas.md#sea-of-sand) (area), [Shiftsand Ruins](dungeons.md#shiftsand-ruins) (dungeon) |
| [Wind Elemental](#wind-elemental) | 78 | 1,150 | 2.4s | Magic/Focused: 463 | Normal | Air | 0 / 0 | 2,212 / 552 | 173–768 Gold Pieces | [Windy Plains](areas.md#windy-plains) (area) |
| [Baby Wurm](#baby-wurm) | 79 | 2,200 | 3s | Melee/Crush: 514 | Normal | Earth | 130 / 0 | 2,263 / 810 | 267–1,030 Gold Pieces | [Sea of Sand](areas.md#sea-of-sand) (area), [Wurm Hunt](dungeons.md#wurm-hunt) (dungeon) |
| [Dark Wizard](#dark-wizard) | 79 | 900 | 2.8s | Magic/Empowered: 365 | Normal | Fire | 0 / 15 | 2,267 / 450 | 160–615 Gold Pieces | [Dreary Barrens](areas.md#dreary-barrens) (area) |
| [Nightwing](#nightwing) | 79 | 890 | 2.8s | Ranged/Accurate: 366 | Normal | Neutral | 40 / 0 | 2,267 / 450 | 160–615 Gold Pieces | [Dreary Barrens](areas.md#dreary-barrens) (area) |
| [Vampire](#vampire) | 79 | 880 | 2.8s | Melee/Stab: 362 | Normal | Neutral | 0 / 0 | 2,267 / 450 | 150–580 Gold Pieces | [Dreary Barrens](areas.md#dreary-barrens) (area) |
| [Soulsmith Lieutenant](#soulsmith-lieutenant) | 80 | 11,000 | 2.1s | Magic/Empowered: 500 | Normal | Air | 0 / 0 | 2,295 / 984 | – | – |
| [Starblighted Mage](#starblighted-mage) | 80 | 1,500 | 2.7s | Magic/Empowered: 445 | Normal | Water | 0 / 0 | 2,281 / 670 | 202–780 Gold Pieces | [Moonscarred Crater](areas.md#moonscarred-crater) (area) |
| [Starblighted Marksman](#starblighted-marksman) | 80 | 1,500 | 2.9s | Ranged/Accurate: 445 | Normal | Fire | 0 / 0 | 2,281 / 670 | 202–780 Gold Pieces | [Moonscarred Crater](areas.md#moonscarred-crater) (area) |
| [Starblighted Warrior](#starblighted-warrior) | 80 | 1,500 | 2.5s | Melee/Block: 446 | Normal | Earth | 0 / 0 | 2,281 / 670 | 202–780 Gold Pieces | [Moonscarred Crater](areas.md#moonscarred-crater) (area) |
| [Dreadspine](#dreadspine) | 81 | 920 | 2.3s | Ranged/Long-Range: 378 | Normal | Neutral | 50 / 0 | 2,301 / 456 | 137–530 Gold Pieces | [Dreary Barrens](areas.md#dreary-barrens) (area) |
| [Moongazer](#moongazer) | 81 | 1,500 | 2.8s | Magic/Empowered: 451 | Normal | Earth | 0 / 15 | 235 / 537 | 150–580 Gold Pieces | [Moonscarred Crater](areas.md#moonscarred-crater) (area) |
| [Zephyr](#zephyr) | 81 | 1,250 | 2.3s | Ranged/Powerful: 428 | Normal | Air | 0 / 0 | 2,302 / 608 | 187–832 Gold Pieces | [Windy Plains](areas.md#windy-plains) (area) |
| [Elder Vampire](#elder-vampire) | 82 | 1,200 | 2.4s | Melee/Stab: 468 | Normal | Neutral | 0 / 0 | 2,327 / 566 | 163–630 Gold Pieces | [Dreary Barrens](areas.md#dreary-barrens) (area) |
| [Scar Golem](#scar-golem) | 82 | 1,250 | 3.2s | Melee/Crush: 457 | Normal | Earth | 110 / 0 | 2,350 / 615 | 170–655 Gold Pieces | [Moonscarred Crater](areas.md#moonscarred-crater) (area), [Blighted Scar](dungeons.md#blighted-scar) (dungeon) |
| [Elder Wyvern](#elder-wyvern) | 83 | 1,400 | 2.9s | Melee/Crush: 495 | Normal | Neutral | 0 / 0 | 2,357 / 659 | 189–730 Gold Pieces | [Gemstone Pinnacles](areas.md#gemstone-pinnacles) (area) |
| [Eraxi, the Blighted Scar](#eraxi-the-blighted-scar) | 83 | 3,600 | 2.7s | Melee/Slash: 466 | Normal | Earth | 60 / 16 | 2,375 / 1,020 | – | [Blighted Scar](dungeons.md#blighted-scar) (dungeon) |
| [Qazarak, the Shiftsand Guardian](#qazarak-the-shiftsand-guardian) | 83 | 2,750 | 2.8s | Magic/Empowered: 488 | Normal | Earth | 0 / 20 | 2,377 / 1,008 | – | [Shiftsand Ruins](dungeons.md#shiftsand-ruins) (dungeon) |
| [Shiftsand Guardian Sentinel](#shiftsand-guardian-sentinel) | 83 | 960 | 2.8s | Magic/Focused: 455 | Normal | Earth | 0 / 15 | 2,377 / 508 | – | [Shiftsand Ruins](dungeons.md#shiftsand-ruins) (dungeon) |
| [Tornadic Elemental](#tornadic-elemental) | 83 | 1,400 | 2.4s | Magic/Empowered: 504 | Normal | Air | 0 / 0 | 2,370 / 659 | 208–928 Gold Pieces | [Windy Plains](areas.md#windy-plains) (area) |
| [Black Dragon](#black-dragon) | 85 | 1,480 | 2.9s | Ranged/Powerful: 504 | Normal | Fire | 0 / 0 | 2,412 / 712 | 200–770 Gold Pieces | [Gemstone Pinnacles](areas.md#gemstone-pinnacles) (area), [Black Dragon's Lair](dungeons.md#black-dragon-s-lair) (dungeon) |
| [Flamberian Defector](#flamberian-defector) | 85 | 13,000 | 2.8s | Ranged/Accurate: 521 | Normal | Fire | 0 / 0 | 2,425 / 1,044 | – | – |
| [Wind Ripper Drake](#wind-ripper-drake) | 85 | 1,530 | 2.3s | Ranged/Accurate: 481 | Normal | Air | 0 / 0 | 2,412 / 749 | 227–1,012 Gold Pieces | [Windy Plains](areas.md#windy-plains) (area) |
| [Blood Imp](#blood-imp) | 86 | 1,480 | 2.4s | Melee/Stab: 398 | Normal | Air | 0 / 0 | 2,439 / 728 | 196–755 Gold Pieces | [Bloodlands](areas.md#bloodlands) (area), [Blood Sanctum](dungeons.md#blood-sanctum) (dungeon) |
| [Sapphire Dragon](#sapphire-dragon) | 86 | 1,550 | 2.9s | Magic/Focused: 509 | Normal | Fire | 0 / 0 | 2,446 / 757 | 209–805 Gold Pieces | [Gemstone Pinnacles](areas.md#gemstone-pinnacles) (area) |
| [Ruby Dragon](#ruby-dragon) | 87 | 1,650 | 2.9s | Melee/Crush: 509 | Normal | Fire | 0 / 0 | 2,467 / 804 | 222–855 Gold Pieces | [Gemstone Pinnacles](areas.md#gemstone-pinnacles) (area) |
| [Blood Hound](#blood-hound) | 88 | 1,700 | 2.6s | Melee/Slash: 486 | Normal | Neutral | 0 / 0 | 2,501 / 813 | 219–845 Gold Pieces | [Bloodlands](areas.md#bloodlands) (area) |
| [Emerald Dragon](#emerald-dragon) | 88 | 1,750 | 2.9s | Ranged/Powerful: 516 | Normal | Fire | 0 / 0 | 2,501 / 851 | 235–905 Gold Pieces | [Gemstone Pinnacles](areas.md#gemstone-pinnacles) (area) |
| [Blood Reaper](#blood-reaper) | 89 | 1,950 | 2.7s | Melee/Slash: 513 | Normal | Water | 0 / 0 | 2,544 / 900 | 244–940 Gold Pieces | [Bloodlands](areas.md#bloodlands) (area) |
| [Drowned Crewman](#drowned-crewman) | 89 | 1,570 | 2.6s | Melee/Slash: 523 | Normal | Water | 0 / 0 | 2,531 / 801 | 212–815 Gold Pieces | [Shipwreck Isles](areas.md#shipwreck-isles) (area) |
| [Shambling Beast - Phase 1](#shambling-beast-phase-1) | 89 | 14,000 | 3.6s | Melee/Crush: 781 | Normal | Earth | 0 / 0 | 2,535 / 1,093 | – | – |
| [Shambling Beast - Phase 2](#shambling-beast-phase-2) | 89 | 14,000 | 3.3s | Ranged/Long-Range: 862 | Normal | Earth | 0 / 0 | 2,535 / 1,093 | – | – |
| [Blood Fiend](#blood-fiend) | 90 | 1,950 | 2.7s | Ranged/Accurate: 514 | Normal | Neutral | 0 / 0 | 2,549 / 900 | 244–940 Gold Pieces | [Bloodlands](areas.md#bloodlands) (area), [Blood Sanctum](dungeons.md#blood-sanctum) (dungeon) |
| [Blood Summoner](#blood-summoner) | 90 | 1,950 | 2.7s | Magic/Focused: 518 | Normal | Water | 0 / 0 | 2,549 / 900 | 244–940 Gold Pieces | [Bloodlands](areas.md#bloodlands) (area), [Blood Sanctum](dungeons.md#blood-sanctum) (dungeon) |
| [Drowned Rifleman](#drowned-rifleman) | 90 | 1,620 | 2.9s | Ranged/Long-Range: 535 | Normal | Water | 0 / 0 | 2,556 / 850 | 218–840 Gold Pieces | [Shipwreck Isles](areas.md#shipwreck-isles) (area) |
| [King Black Dragon](#king-black-dragon) | 90 | 6,600 | 3s | Ranged/Powerful: 515 | Normal | Fire | 0 / 0 | 2,555 / 1,081 | – | [Black Dragon's Lair](dungeons.md#black-dragon-s-lair) (dungeon) |
| [Tri Horned Kracken](#tri-horned-kracken) | 90 | 17,000 | 4s | Melee/Stab: 378 | Normal | Water | 0 / 0 | 2,569 / 1,105 | – | – |
| [Drowned Possessor](#drowned-possessor) | 91 | 1,680 | 2.8s | Magic/Empowered: 540 | Normal | Water | 0 / 0 | 2,590 / 859 | 226–870 Gold Pieces | [Shipwreck Isles](areas.md#shipwreck-isles) (area) |
| [Drowned Quartermaster](#drowned-quartermaster) | 91 | 1,680 | 2.6s | Melee/Slash: 542 | Normal | Water | 0 / 0 | 2,590 / 859 | 226–870 Gold Pieces | [Shipwreck Isles](areas.md#shipwreck-isles) (area) |
| [Sanguis, the Crimson Arcanist](#sanguis-the-crimson-arcanist) | 91 | 3,700 | 2.8s | Magic/Focused: 470 | Normal | Water | 0 / 0 | 2,583 / 1,105 | – | [Blood Sanctum](dungeons.md#blood-sanctum) (dungeon) |
| [Drowned Pirate Captain](#drowned-pirate-captain) | 92 | 1,750 | 2.6s | Melee/Block: 546 | Normal | Water | 0 / 0 | 2,609 / 899 | 235–905 Gold Pieces | [Shipwreck Isles](areas.md#shipwreck-isles) (area) |
| [Kelsarin Skirmisher](#kelsarin-skirmisher) | 92 | 1,480 | 2.4s | Ranged/Accurate: 590 | Normal | Earth | 0 / 0 | 2,631 / 778 | 200–770 Gold Pieces | [Kelsarin Wastes](areas.md#kelsarin-wastes) (area) |
| [Sand Wurm](#sand-wurm) | 92 | 12,000 | 3.4s | Melee/Crush: 541 | Normal | Earth | 180 / 0 | 2,611 / 1,129 | – | [Wurm Hunt](dungeons.md#wurm-hunt) (dungeon) |
| [Storm Beast](#storm-beast) | 92 | 1,650 | 2.8s | Melee/Crush: 491 | Normal | Neutral | 90 / 0 | 2,620 / 850 | 222–855 Gold Pieces | [Storm Valley](areas.md#storm-valley) (area) |
| [Storm Dragon](#storm-dragon) | 92 | 4,200 | 3s | Ranged/Powerful: 495 | Normal | Air | 0 / 0 | 2,631 / 940 | 280–1,080 Gold Pieces | [Storm Valley](areas.md#storm-valley) (area) |
| [Storm Elemental](#storm-elemental) | 92 | 1,560 | 2.8s | Magic/Empowered: 406 | Normal | Air | 0 / 0 | 2,611 / 810 | 210–810 Gold Pieces | [Storm Valley](areas.md#storm-valley) (area) |
| [Storm Fang](#storm-fang) | 92 | 1,480 | 2.4s | Melee/Stab: 487 | Normal | Air | 0 / 0 | 2,611 / 770 | 200–770 Gold Pieces | [Storm Valley](areas.md#storm-valley) (area) |
| [Storm Lynx](#storm-lynx) | 92 | 1,400 | 2.6s | Ranged/Powerful: 486 | Normal | Air | 0 / 0 | 2,611 / 730 | 189–730 Gold Pieces | [Storm Valley](areas.md#storm-valley) (area) |
| [Bramble Serpent](#bramble-serpent) | 93 | 16,000 | 3.1s | Melee/Block: 630 | Normal | Neutral | 120 / 0 | 2,654 / 1,142 | – | – |
| [Kelsarin Archer](#kelsarin-archer) | 93 | 1,560 | 2.7s | Ranged/Long-Range: 593 | Normal | Earth | 0 / 0 | 2,645 / 818 | 210–810 Gold Pieces | [Kelsarin Wastes](areas.md#kelsarin-wastes) (area) |
| [Kelsarin Mauler](#kelsarin-mauler) | 93 | 1,520 | 3.3s | Melee/Crush: 594 | Normal | Earth | 0 / 0 | 2,654 / 818 | 205–790 Gold Pieces | [Kelsarin Wastes](areas.md#kelsarin-wastes) (area) |
| [Kelsarin Wastelander](#kelsarin-wastelander) | 93 | 1,450 | 2.6s | Melee/Slash: 471 | Normal | Neutral | 0 / 0 | 2,636 / 778 | 196–755 Gold Pieces | [Kelsarin Wastes](areas.md#kelsarin-wastes) (area) |
| [Dracolith](#dracolith) | 94 | 1,250 | 3.2s | Ranged/Powerful: 536 | Normal | Fire | 75 / 0 | 2,666 / 704 | 211–812 Gold Pieces | [Dracolith Caverns](areas.md#dracolith-caverns) (area) |
| [Dracolith Wyrm](#dracolith-wyrm) | 94 | 1,280 | 3.2s | Magic/Empowered: 536 | Normal | Fire | 85 / 0 | 2,666 / 704 | 215–830 Gold Pieces | [Dracolith Caverns](areas.md#dracolith-caverns) (area) |
| [Kelsarin Warmage](#kelsarin-warmage) | 94 | 1,590 | 2.7s | Magic/Empowered: 593 | Normal | Earth | 0 / 0 | 2,666 / 827 | 214–825 Gold Pieces | [Kelsarin Wastes](areas.md#kelsarin-wastes) (area) |
| [Krakeling](#krakeling) | 94 | 2,550 | 3s | Melee/Crush: 490 | Normal | Water | 0 / 0 | 2,679 / 950 | 339–1,305 Gold Pieces | [Drowned Abyss](areas.md#drowned-abyss) (area), [Kraken's Domain](dungeons.md#kraken-s-domain) (dungeon) |
| [Dracolith Ravager](#dracolith-ravager) | 95 | 1,330 | 3.2s | Melee/Crush: 538 | Normal | Fire | 100 / 0 | 2,695 / 753 | 224–862 Gold Pieces | [Dracolith Caverns](areas.md#dracolith-caverns) (area) |
| [Dracolith Spitfire](#dracolith-spitfire) | 95 | 1,360 | 3.2s | Ranged/Accurate: 540 | Normal | Fire | 100 / 0 | 2,700 / 753 | 228–880 Gold Pieces | [Dracolith Caverns](areas.md#dracolith-caverns) (area) |
| [Dracolith Tyrant](#dracolith-tyrant) | 95 | 1,480 | 3.2s | Magic/Empowered: 433 | Normal | Fire | 100 / 0 | 2,707 / 803 | 235–905 Gold Pieces | [Dracolith Caverns](areas.md#dracolith-caverns) (area) |
| [Drowned Flayer](#drowned-flayer) | 95 | 2,470 | 2.6s | Melee/Slash: 544 | Normal | Water | 0 / 0 | 2,688 / 950 | 329–1,265 Gold Pieces | [Drowned Abyss](areas.md#drowned-abyss) (area) |
| [Drowned One](#drowned-one) | 95 | 2,100 | 2.6s | Magic/Focused: 544 | Normal | Water | 0 / 0 | 2,693 / 950 | 280–1,080 Gold Pieces | [Drowned Abyss](areas.md#drowned-abyss) (area) |
| [Drowned Vessel](#drowned-vessel) | 95 | 2,150 | 2.6s | Ranged/Long-Range: 435 | Normal | Water | 0 / 0 | 2,693 / 950 | 287–1,105 Gold Pieces | [Drowned Abyss](areas.md#drowned-abyss) (area) |
| [Soulsmith Corruptor](#soulsmith-corruptor) | 95 | 15,000 | 2.9s | Magic/Empowered: 851 | Normal | Water | 0 / 0 | 2,714 / 1,166 | – | – |
| [Drowned Overmind](#drowned-overmind) | 96 | 2,600 | 3s | Magic/Focused: 546 | Normal | Water | 0 / 0 | 2,720 / 950 | 345–1,330 Gold Pieces | [Drowned Abyss](areas.md#drowned-abyss) (area) |
| [Kraken, the Drowned Overlord](#kraken-the-drowned-overlord) | 96 | 19,000 | 4.2s | Magic/Empowered: 461 | Normal | Water | 0 / 0 | 2,734 / 1,154 | – | [Kraken's Domain](dungeons.md#kraken-s-domain) (dungeon) |
| [Lunar Entity](#lunar-entity) | 97 | 19,000 | 3.2s | Ranged/Powerful: 540 | Normal | Neutral | 0 / 30 | 2,769 / 1,190 | – | – |
| [Malformed Blood Titan - Phase 1](#malformed-blood-titan-phase-1) | 99 | 28,000 | 3.8s | Melee/Crush: 719 | Normal | Water | 0 / 0 | 2,824 / 1,215 | – | – |
| [Malformed Blood Titan - Phase 2](#malformed-blood-titan-phase-2) | 99 | 28,000 | 3.8s | Ranged/Powerful: 718 | Normal | Water | 0 / 0 | 2,824 / 1,215 | – | – |
| [Malformed Blood Titan - Phase 3](#malformed-blood-titan-phase-3) | 99 | 28,000 | 3.8s | Magic/Empowered: 718 | Normal | Water | 0 / 25 | 2,824 / 1,215 | – | – |
| [Rassal](#rassal) | 99 | 25,000 | 2.8s | Magic/Empowered: 610 | Normal | Water | 0 / 0 | 2,824 / 1,215 | – | – |

## Chi tiết từng quái

### Archery Target

- Combat lv **1**, HP **10**, tốc độ đánh 6s, damage type Normal, element Neutral
- Max hit: Ranged/Long-Range: 3
- Armour 0, Ward 0, Power rating 56, Protection rating 1
- Skill levels: Hitpoints 1, Attack 1, Strength 1, Defence 2, Ranged 1, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 6,000, Long-Range Attack Bonus: 23, Ranged Strength Bonus: -69, Stab Defence Bonus: -8, Slash Defence Bonus: -10, Block Defence Bonus: -7, Crush Defence Bonus: -7, Accurate Defence Bonus: 0, Powerful Defence Bonus: 8, Long-Range Defence Bonus: 2, Empowered Defence Bonus: 10, Focused Defence Bonus: 8, Power rating (Normal Damage): 56, Protection rating (Normal Damage): 1
- Nơi xuất hiện: [Act 1 - Pointy Preparation](areas.md#act-1-pointy-preparation) (area)
- Passives:
  - **Ranged Vulnerable**: Immune to Melee; Immune to Magic
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Golbin

- Combat lv **1**, HP **20**, tốc độ đánh 2.4s, damage type Normal, element Neutral
- Max hit: Melee/Stab: 8
- Armour 0, Ward 0, Power rating 63, Protection rating 1
- Skill levels: Hitpoints 2, Attack 2, Strength 1, Defence 1, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Attack Bonus: 11, Stab Defence Bonus: 4, Slash Defence Bonus: 6, Crush Defence Bonus: -3, Block Defence Bonus: -6, Accurate Defence Bonus: -1, Powerful Defence Bonus: 10, Long-Range Defence Bonus: 7, Empowered Defence Bonus: -5, Focused Defence Bonus: -11, Melee Strength Bonus: -50, Power rating (Normal Damage): 63, Protection rating (Normal Damage): 1
- Nơi xuất hiện: [Golbin Forest](areas.md#golbin-forest) (area), [Hobgolbin Camp](dungeons.md#hobgolbin-camp) (dungeon)
- Tiền rơi: 10–40 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Stone](../items/README.md) | 1 | 15/23 | 100% | 65.217% |
| [Shrimp](../items/README.md) | 1 | 5/23 | 100% | 21.739% |
| [Stone Helmet](../items/README.md) | 1 | 2/23 | 100% | 8.696% |
| [Stone Sword](../items/README.md) | 1 | 1/23 | 100% | 4.348% |

### Golbin Scout

- Combat lv **1**, HP **20**, tốc độ đánh 2.6s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 10
- Armour 0, Ward 0, Power rating 83, Protection rating 1
- Skill levels: Hitpoints 2, Attack 1, Strength 1, Defence 2, Ranged 3, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: -1, Slash Defence Bonus: -8, Crush Defence Bonus: -1, Block Defence Bonus: -5, Accurate Attack Bonus: 25, Accurate Defence Bonus: 7, Powerful Defence Bonus: 1, Long-Range Defence Bonus: 14, Empowered Defence Bonus: 25, Focused Defence Bonus: 21, Ranged Strength Bonus: -45, Power rating (Normal Damage): 83, Protection rating (Normal Damage): 1
- Nơi xuất hiện: [Golbin Forest](areas.md#golbin-forest) (area)
- Tiền rơi: 10–40 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Stone Arrows](../items/README.md) | 1–3 | 7/16 | 50% | 21.875% |
| [Stick](../items/README.md) | 1–3 | 5/16 | 50% | 15.625% |
| [Headless Arrows](../items/README.md) | 3–5 | 3/16 | 50% | 9.375% |
| [Normal Bow](../items/README.md) | 1 | 1/16 | 50% | 3.125% |

### Mind Golbin

- Combat lv **2**, HP **20**, tốc độ đánh 2.8s, damage type Normal, element Earth
- Max hit: Magic/Empowered: 12
- Armour 0, Ward 0, Power rating 104, Protection rating 2
- Skill levels: Hitpoints 2, Attack 1, Strength 1, Defence 3, Ranged 1, Magic 4
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 18, Slash Defence Bonus: 15, Crush Defence Bonus: 18, Block Defence Bonus: 22, Accurate Defence Bonus: -6, Powerful Defence Bonus: -3, Long-Range Defence Bonus: -6, Empowered Attack Bonus: 16, Empowered Defence Bonus: 14, Focused Defence Bonus: 18, Spell Max Hit: 12, Power rating (Normal Damage): 104, Protection rating (Normal Damage): 2
- Nơi xuất hiện: [Golbin Forest](areas.md#golbin-forest) (area), [Hobgolbin Camp](dungeons.md#hobgolbin-camp) (dungeon)
- Tiền rơi: 10–40 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Air Rune](../items/README.md) | 1–6 | 10/21 | 69% | 32.857% |
| [Mind Rune](../items/README.md) | 1–6 | 7/21 | 69% | 23% |
| [Unpowered Orb](../items/README.md) | 1 | 3/21 | 69% | 9.857% |
| [Basic Wizard Hat](../items/README.md) | 1 | 1/21 | 69% | 3.286% |

### Golbin Ambusher

- Combat lv **4**, HP **40**, tốc độ đánh 2.1s, damage type Normal, element Neutral
- Max hit: Melee/Stab: 14
- Armour 0, Ward 0, Power rating 164, Protection rating 3
- Skill levels: Hitpoints 4, Attack 6, Strength 5, Defence 5, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,100, Stab Attack Bonus: 17, Stab Defence Bonus: 19, Slash Defence Bonus: 23, Crush Defence Bonus: 5, Accurate Defence Bonus: 10, Powerful Defence Bonus: 29, Long-Range Defence Bonus: 24, Empowered Defence Bonus: 8, Focused Defence Bonus: -4, Melee Strength Bonus: -35, Power rating (Normal Damage): 164, Protection rating (Normal Damage): 3
- Nơi xuất hiện: [Golbin Forest](areas.md#golbin-forest) (area)
- Tiền rơi: 13–50 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Copper Dagger](../items/README.md) | 1 | 12/20 | 50% | 30% |
| [Iron Dagger](../items/README.md) | 1 | 4/20 | 50% | 10% |
| [Rope](../items/README.md) | 3–5 | 3/20 | 50% | 7.5% |
| [Silver Topaz Ring](../items/README.md) | 1 | 1/20 | 50% | 2.5% |

### Evil Plant

- Combat lv **5**, HP **40**, tốc độ đánh 2.4s, damage type Normal, element Neutral
- Max hit: Ranged/Long-Range: 12
- Armour 0, Ward 0, Power rating 173, Protection rating 3
- Skill levels: Hitpoints 4, Attack 1, Strength 1, Defence 5, Ranged 8, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,400, Slash Defence Bonus: -3, Crush Defence Bonus: 1, Block Defence Bonus: 1, Accurate Defence Bonus: 15, Powerful Defence Bonus: 29, Long-Range Attack Bonus: 33, Long-Range Defence Bonus: 20, Empowered Defence Bonus: 55, Focused Defence Bonus: 48, Ranged Strength Bonus: -45, Power rating (Normal Damage): 173, Protection rating (Normal Damage): 3
- Nơi xuất hiện: [Corrupted Farmlands](areas.md#corrupted-farmlands) (area)
- Tiền rơi: 13–50 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Potato](../items/README.md) | 1–3 | 30/31 | 100% | 96.774% |
| [Potato Seed](../items/README.md) | 1–3 | 1/31 | 100% | 3.226% |

### Giant Chicken

- Combat lv **7**, HP **50**, tốc độ đánh 2.9s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 18
- Armour 0, Ward 0, Power rating 232, Protection rating 4
- Skill levels: Hitpoints 5, Attack 8, Strength 9, Defence 7, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 2,900, Stab Defence Bonus: 34, Slash Defence Bonus: 5, Crush Attack Bonus: 21, Crush Defence Bonus: 28, Block Defence Bonus: 46, Accurate Defence Bonus: 5, Powerful Defence Bonus: 28, Long-Range Defence Bonus: 16, Empowered Defence Bonus: -1, Focused Defence Bonus: 15, Melee Strength Bonus: -30, Power rating (Normal Damage): 232, Protection rating (Normal Damage): 4
- Nơi xuất hiện: [Corrupted Farmlands](areas.md#corrupted-farmlands) (area)
- Tiền rơi: 14–55 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Raw Chicken](../items/README.md) | 5–10 | 1/2 | 100% | 50% |
| [Feathers](../items/README.md) | 40–70 | 1/2 | 100% | 50% |

### Enraged Boar

- Combat lv **8**, HP **120**, tốc độ đánh 3s, damage type Normal, element Neutral
- Max hit: Melee/Stab: 52
- Armour 0, Ward 0, Power rating 261, Protection rating 8
- Skill levels: Hitpoints 12, Attack 8, Strength 6, Defence 15, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 3,000, Stab Attack Bonus: 26, Melee Strength Bonus: 69, Stab Defence Bonus: 46, Slash Defence Bonus: 53, Block Defence Bonus: 14, Crush Defence Bonus: 22, Accurate Defence Bonus: 30, Powerful Defence Bonus: 62, Long-Range Defence Bonus: 54, Empowered Defence Bonus: -9, Focused Defence Bonus: -1, Power rating (Normal Damage): 261, Protection rating (Normal Damage): 8
- Nơi xuất hiện: [Act 1 - Boarish Bonfire](areas.md#act-1-boarish-bonfire) (area)
- Special attacks:
  - [Charge](attacks.md#charge) (25% mỗi lượt): 100% normal damage; pre-hit: Haste (1 lượt) → bản thân; on-hit: 20% Stun (1 lượt) → mục tiêu
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Magic Cow

- Combat lv **9**, HP **60**, tốc độ đánh 2.6s, damage type Normal, element Air
- Max hit: Magic/Focused: 24
- Armour 0, Ward 0, Power rating 283, Protection rating 5
- Skill levels: Hitpoints 6, Attack 1, Strength 1, Defence 9, Ranged 1, Magic 14
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 42, Slash Defence Bonus: 49, Crush Defence Bonus: 15, Block Defence Bonus: 49, Accurate Defence Bonus: 2, Powerful Defence Bonus: -4, Long-Range Defence Bonus: 9, Empowered Defence Bonus: 37, Focused Attack Bonus: 29, Focused Defence Bonus: 45, Spell Max Hit: 23, Power rating (Normal Damage): 283, Protection rating (Normal Damage): 5
- Nơi xuất hiện: [Corrupted Farmlands](areas.md#corrupted-farmlands) (area), [Harvest Farm](dungeons.md#harvest-farm) (dungeon)
- Tiền rơi: 15–60 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Raw Beef](../items/README.md) | 5–10 | 20/41 | 100% | 48.78% |
| [Cowhide](../items/README.md) | 5–10 | 20/41 | 100% | 48.78% |
| [Magic Cowhide](../items/README.md) | 1 | 1/41 | 100% | 2.439% |

### Green Slime

- Combat lv **12**, HP **50**, tốc độ đánh 2.2s, damage type Normal, element Earth
- Max hit: Melee/Block: 29
- Armour 0, Ward 0, Power rating 376, Protection rating 23
- Skill levels: Hitpoints 5, Attack 15, Strength 14, Defence 12, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 2,200, Stab Defence Bonus: 83, Slash Defence Bonus: 43, Crush Defence Bonus: 22, Block Attack Bonus: 34, Block Defence Bonus: 63, Accurate Defence Bonus: 73, Powerful Defence Bonus: 32, Long-Range Defence Bonus: 83, Empowered Defence Bonus: 14, Focused Defence Bonus: 46, Melee Strength Bonus: -14, Power rating (Normal Damage): 376, Protection rating (Normal Damage): 23
- Nơi xuất hiện: [Slime Forest](areas.md#slime-forest) (area)
- Passives:
  - **Slime**: gây Rejuvenate lên bản thân (đầu trận)
- Tiền rơi: 29–119 Gold Pieces
- Guaranteed drops: 2–5× [Slime](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Copper Sword](../items/README.md) | 1 | 4/11 | 25% | 9.091% |
| [Iron Sword](../items/README.md) | 1 | 3/11 | 25% | 6.818% |
| [Iron Boots](../items/README.md) | 1 | 3/11 | 25% | 6.818% |
| [Amulet of Melee](../items/README.md) | 1 | 1/11 | 25% | 2.273% |

### Hobgolbin

- Combat lv **12**, HP **70**, tốc độ đánh 3.1s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 26
- Armour 0, Ward 0, Power rating 367, Protection rating 23
- Skill levels: Hitpoints 7, Attack 12, Strength 16, Defence 12, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,100, Stab Defence Bonus: 56, Slash Defence Bonus: 15, Crush Attack Bonus: 29, Crush Defence Bonus: 48, Block Defence Bonus: 73, Accurate Defence Bonus: 15, Powerful Defence Bonus: 48, Long-Range Defence Bonus: 31, Empowered Defence Bonus: 7, Focused Defence Bonus: 33, Melee Strength Bonus: -23, Power rating (Normal Damage): 367, Protection rating (Normal Damage): 23
- Nơi xuất hiện: [Golbin Forest](areas.md#golbin-forest) (area), [Hobgolbin Camp](dungeons.md#hobgolbin-camp) (dungeon)
- Tiền rơi: 17–65 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Copper Mallet](../items/README.md) | 1 | 10/22 | 50% | 22.727% |
| [Beef](../items/README.md) | 1–5 | 6/22 | 50% | 13.636% |
| [Iron Mallet](../items/README.md) | 1 | 3/22 | 50% | 6.818% |
| [Iron Boots](../items/README.md) | 1 | 2/22 | 50% | 4.545% |
| [Penril Herb Seed](../items/README.md) | 2 | 1/22 | 50% | 2.273% |

### Red Slime

- Combat lv **14**, HP **60**, tốc độ đánh 2.2s, damage type Normal, element Fire
- Max hit: Ranged/Long-Range: 34
- Armour 0, Ward 0, Power rating 427, Protection rating 27
- Skill levels: Hitpoints 6, Attack 1, Strength 1, Defence 14, Ranged 22, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,200, Stab Defence Bonus: 23, Slash Defence Bonus: 16, Crush Defence Bonus: 27, Block Defence Bonus: 27, Accurate Defence Bonus: 61, Powerful Defence Bonus: 96, Long-Range Attack Bonus: 67, Long-Range Defence Bonus: 73, Empowered Defence Bonus: 183, Focused Defence Bonus: 165, Ranged Strength Bonus: -15, Power rating (Normal Damage): 427, Protection rating (Normal Damage): 27
- Nơi xuất hiện: [Slime Forest](areas.md#slime-forest) (area)
- Passives:
  - **Slime**: gây Rejuvenate lên bản thân (đầu trận)
- Tiền rơi: 31–126 Gold Pieces
- Guaranteed drops: 2–5× [Slime](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Copper Arrows](../items/README.md) | 1–30 | 3/8 | 25% | 9.375% |
| [Iron Arrows](../items/README.md) | 1–30 | 2/8 | 25% | 6.25% |
| [Oak Bow](../items/README.md) | 1 | 2/8 | 25% | 6.25% |
| [Amulet of Ranged](../items/README.md) | 1 | 1/8 | 25% | 3.125% |

### Ghelbak, the Hob Chief

- Combat lv **15**, HP **160**, tốc độ đánh 3.1s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 38
- Armour 0, Ward 0, Power rating 461, Protection rating 194
- Skill levels: Hitpoints 16, Attack 18, Strength 18, Defence 15, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,100, Stab Defence Bonus: 105, Slash Defence Bonus: 36, Crush Attack Bonus: 48, Crush Defence Bonus: 91, Block Defence Bonus: 132, Accurate Defence Bonus: 36, Powerful Defence Bonus: 91, Long-Range Defence Bonus: 64, Empowered Defence Bonus: 26, Focused Defence Bonus: 70, Melee Strength Bonus: -2, Power rating (Normal Damage): 461, Protection rating (Normal Damage): 194
- Nơi xuất hiện: [Hobgolbin Camp](dungeons.md#hobgolbin-camp) (dungeon)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Scarecrow

- Combat lv **15**, HP **80**, tốc độ đánh 2.6s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 36
- Armour 0, Ward 0, Power rating 452, Protection rating 29
- Skill levels: Hitpoints 8, Attack 18, Strength 17, Defence 15, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 21, Slash Attack Bonus: 32, Slash Defence Bonus: 60, Crush Defence Bonus: 70, Block Defence Bonus: 64, Accurate Defence Bonus: 73, Powerful Defence Bonus: 40, Long-Range Defence Bonus: 89, Empowered Defence Bonus: 43, Focused Defence Bonus: 12, Melee Strength Bonus: -5, Power rating (Normal Damage): 452, Protection rating (Normal Damage): 29
- Nơi xuất hiện: [Corrupted Farmlands](areas.md#corrupted-farmlands) (area)
- Tiền rơi: 18–70 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Potato Seed](../items/README.md) | 1 | 8/26 | 25% | 7.692% |
| [Onion Seed](../items/README.md) | 1 | 7/26 | 25% | 6.731% |
| [Penril Herb Seed](../items/README.md) | 1–2 | 5/26 | 25% | 4.808% |
| [Sourweed Herb Seed](../items/README.md) | 1–2 | 4/26 | 25% | 3.846% |
| [Farmer's Scythe](../items/README.md) | 1 | 2/26 | 25% | 1.923% |

### Blue Slime

- Combat lv **16**, HP **70**, tốc độ đánh 2.2s, damage type Normal, element Water
- Max hit: Magic/Focused: 38
- Armour 0, Ward 0, Power rating 482, Protection rating 31
- Skill levels: Hitpoints 7, Attack 1, Strength 1, Defence 16, Ranged 1, Magic 25
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,200, Stab Defence Bonus: 96, Slash Defence Bonus: 109, Crush Defence Bonus: 45, Block Defence Bonus: 109, Accurate Defence Bonus: 20, Powerful Defence Bonus: 7, Long-Range Defence Bonus: 32, Empowered Defence Bonus: 89, Focused Attack Bonus: 54, Focused Defence Bonus: 104, Spell Max Hit: 34, Power rating (Normal Damage): 482, Protection rating (Normal Damage): 31
- Nơi xuất hiện: [Slime Forest](areas.md#slime-forest) (area)
- Passives:
  - **Slime**: gây Rejuvenate lên bản thân (đầu trận)
- Tiền rơi: 32–132 Gold Pieces
- Guaranteed drops: 2–5× [Slime](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Water Rune](../items/README.md) | 1–30 | 3/8 | 25% | 9.375% |
| [Earth Rune](../items/README.md) | 1–30 | 2/8 | 25% | 6.25% |
| [Water Staff](../items/README.md) | 1 | 2/8 | 25% | 6.25% |
| [Amulet of Magic](../items/README.md) | 1 | 1/8 | 25% | 3.125% |

### Jack O Lantern

- Combat lv **21**, HP **130**, tốc độ đánh 2.8s, damage type Normal, element Fire
- Max hit: Magic/Empowered: 70
- Armour 0, Ward 0, Power rating 626, Protection rating 49
- Skill levels: Hitpoints 13, Attack 1, Strength 1, Defence 21, Ranged 1, Magic 33
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 110, Slash Defence Bonus: 97, Crush Defence Bonus: 110, Block Defence Bonus: 123, Accurate Defence Bonus: 20, Powerful Defence Bonus: 33, Long-Range Defence Bonus: 23, Empowered Attack Bonus: 56, Empowered Defence Bonus: 105, Focused Defence Bonus: 121, Spell Max Hit: 60, Power rating (Normal Damage): 626, Protection rating (Normal Damage): 49
- Nơi xuất hiện: [Corrupted Farmlands](areas.md#corrupted-farmlands) (area), [Harvest Farm](dungeons.md#harvest-farm) (dungeon)
- Tiền rơi: 24–95 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Lettuce Seed](../items/README.md) | 1 | 60/123 | 10% | 4.878% |
| [Mantalyme Herb Seed](../items/README.md) | 2 | 40/123 | 10% | 3.252% |
| [Pumpkin Head](../items/README.md) | 1 | 20/123 | 10% | 1.626% |
| [Pumpkin](../items/README.md) | 1–3 | 2/123 | 10% | 0.163% |
| [Pumpkin Seed](../items/README.md) | 1 | 1/123 | 10% | 0.081% |

### Black Slime

- Combat lv **22**, HP **100**, tốc độ đánh 2.2s, damage type Normal, element Air
- Max hit: Ranged/Powerful: 87
- Armour 0, Ward 0, Power rating 660, Protection rating 51
- Skill levels: Hitpoints 10, Attack 1, Strength 1, Defence 22, Ranged 35, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,200, Stab Defence Bonus: 42, Slash Defence Bonus: 48, Crush Defence Bonus: 48, Block Defence Bonus: 65, Accurate Defence Bonus: 99, Powerful Attack Bonus: 92, Powerful Defence Bonus: 115, Long-Range Defence Bonus: 82, Empowered Defence Bonus: 257, Focused Defence Bonus: 285, Ranged Strength Bonus: 37, Power rating (Normal Damage): 660, Protection rating (Normal Damage): 51
- Nơi xuất hiện: [Slime Forest](areas.md#slime-forest) (area)
- Passives:
  - **Slime**: gây Rejuvenate lên bản thân (đầu trận)
- Tiền rơi: 36–151 Gold Pieces
- Guaranteed drops: 4–8× [Slime](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Topaz Bolts](../items/README.md) | 1–20 | 3/7 | 20% | 8.571% |
| [Iron Crossbow](../items/README.md) | 1 | 2/7 | 20% | 5.714% |
| [Steel Crossbow](../items/README.md) | 1 | 1/7 | 20% | 2.857% |
| [Hard Leather Cowl](../items/README.md) | 1 | 1/7 | 20% | 2.857% |

### Bee

- Combat lv **23**, HP **140**, tốc độ đánh 1.4s, damage type Normal, element Air
- Max hit: Ranged/Long-Range: 85
- Armour 0, Ward 0, Power rating 681, Protection rating 54
- Skill levels: Hitpoints 14, Attack 1, Strength 1, Defence 23, Ranged 36, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 1,400, Stab Defence Bonus: 71, Slash Defence Bonus: 56, Crush Defence Bonus: 81, Block Defence Bonus: 81, Accurate Defence Bonus: 155, Powerful Defence Bonus: 230, Long-Range Attack Bonus: 94, Long-Range Defence Bonus: 180, Empowered Defence Bonus: 441, Focused Defence Bonus: 399, Ranged Strength Bonus: 33, Power rating (Normal Damage): 681, Protection rating (Normal Damage): 54
- Nơi xuất hiện: [Stinging Nest](areas.md#stinging-nest) (area)
- Passives:
  - **Stinger**: 30% gây Sting lên đối thủ (khi đánh trúng)
- Tiền rơi: 42–177 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Honey](../items/README.md) | 5–10 | 2/4 | 50% | 25% |
| [Stinger](../items/README.md) | 1 | 1/4 | 50% | 12.5% |
| [Flax](../items/README.md) | 3–6 | 1/4 | 50% | 12.5% |

### Undead Farmer

- Combat lv **23**, HP **150**, tốc độ đánh 2.6s, damage type Normal, element Neutral
- Max hit: Melee/Stab: 59
- Armour 0, Ward 0, Power rating 686, Protection rating 38
- Skill levels: Hitpoints 15, Attack 30, Strength 30, Defence 16, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Attack Bonus: 43, Stab Defence Bonus: 79, Slash Defence Bonus: 88, Crush Defence Bonus: 42, Block Defence Bonus: 30, Accurate Defence Bonus: 54, Powerful Defence Bonus: 103, Long-Range Defence Bonus: 91, Empowered Defence Bonus: 60, Focused Defence Bonus: 21, Melee Strength Bonus: 10, Power rating (Normal Damage): 686, Protection rating (Normal Damage): 38
- Nơi xuất hiện: [Harvest Farm](dungeons.md#harvest-farm) (dungeon)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Grumpy Golem

- Combat lv **25**, HP **250**, tốc độ đánh 3.3s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 108
- Armour 30, Ward 0, Power rating 740, Protection rating 69
- Skill levels: Hitpoints 25, Attack 26, Strength 33, Defence 25, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,300, Crush Attack Bonus: 49, Melee Strength Bonus: 69, Stab Defence Bonus: 115, Slash Defence Bonus: 41, Block Defence Bonus: 145, Crush Defence Bonus: 8, Accurate Defence Bonus: 117, Powerful Defence Bonus: 252, Long-Range Defence Bonus: 184, Empowered Defence Bonus: 11, Focused Defence Bonus: 41, Armour: 30, Power rating (Normal Damage): 740, Protection rating (Normal Damage): 69
- Nơi xuất hiện: [Act 1 - Rocky Rumble](areas.md#act-1-rocky-rumble) (area)
- Special attacks:
  - [Rock Slam](attacks.md#rock-slam) (25% mỗi lượt): 2× 80% normal damage (cách 400ms); on-hit: 30% Staggered (2 lượt) → mục tiêu
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Mangrove Strider

- Combat lv **26**, HP **100**, tốc độ đánh 2s, damage type Normal, element Water
- Max hit: Melee/Stab: 79
- Armour 0, Ward 0, Power rating 775, Protection rating 61
- Skill levels: Hitpoints 10, Attack 33, Strength 29, Defence 26, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,000, Stab Attack Bonus: 51, Stab Defence Bonus: 105, Slash Defence Bonus: 117, Crush Defence Bonus: 59, Block Defence Bonus: 43, Accurate Defence Bonus: 74, Powerful Defence Bonus: 136, Long-Range Defence Bonus: 120, Empowered Defence Bonus: 83, Focused Defence Bonus: 32, Melee Strength Bonus: 40, Power rating (Normal Damage): 775, Protection rating (Normal Damage): 61
- Nơi xuất hiện: [Green Mangroves](areas.md#green-mangroves) (area)
- Tiền rơi: 20–80 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Ambervine Leaf](../items/README.md) | 5–25 | 2/3 | 100% | 66.667% |
| [Spikemoss Leaf](../items/README.md) | 5–25 | 1/3 | 100% | 33.333% |

### Morgis, the Grave Corruptor

- Combat lv **26**, HP **300**, tốc độ đánh 2.8s, damage type Normal, element Fire
- Max hit: Magic/Empowered: 98
- Armour 0, Ward 0, Power rating 756, Protection rating 328
- Skill levels: Hitpoints 30, Attack 1, Strength 1, Defence 26, Ranged 1, Magic 40
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 199, Slash Defence Bonus: 177, Crush Defence Bonus: 199, Block Defence Bonus: 221, Accurate Defence Bonus: 47, Powerful Defence Bonus: 69, Long-Range Defence Bonus: 51, Empowered Attack Bonus: 99, Empowered Defence Bonus: 195, Focused Defence Bonus: 221, Spell Max Hit: 82, Power rating (Normal Damage): 756, Protection rating (Normal Damage): 328
- Nơi xuất hiện: [Harvest Farm](dungeons.md#harvest-farm) (dungeon)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Giant Bee

- Combat lv **27**, HP **190**, tốc độ đánh 1.6s, damage type Normal, element Air
- Max hit: Ranged/Accurate: 107
- Armour 0, Ward 0, Power rating 811, Protection rating 78
- Skill levels: Hitpoints 19, Attack 1, Strength 1, Defence 28, Ranged 43, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 1,600, Stab Defence Bonus: 129, Slash Defence Bonus: 70, Crush Defence Bonus: 129, Block Defence Bonus: 100, Accurate Attack Bonus: 109, Accurate Defence Bonus: 218, Powerful Defence Bonus: 159, Long-Range Defence Bonus: 277, Empowered Defence Bonus: 531, Focused Defence Bonus: 481, Ranged Strength Bonus: 45, Power rating (Normal Damage): 811, Protection rating (Normal Damage): 78
- Nơi xuất hiện: [Stinging Nest](areas.md#stinging-nest) (area)
- Passives:
  - **Stinger**: 30% gây Sting lên đối thủ (khi đánh trúng)
- Tiền rơi: 49–209 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Honey](../items/README.md) | 10–20 | 500/906 | 40% | 22.075% |
| [Stinger](../items/README.md) | 1 | 400/906 | 40% | 17.66% |
| [Beekeeper Coveralls](../items/README.md) | 1 | 5/906 | 40% | 0.221% |
| [Sunflower Seed](../items/README.md) | 1 | 1/906 | 40% | 0.044% |

### Bog Bloomer

- Combat lv **28**, HP **180**, tốc độ đánh 2.8s, damage type Normal, element Air
- Max hit: Magic/Focused: 107
- Armour 0, Ward 0, Power rating 839, Protection rating 65
- Skill levels: Hitpoints 18, Attack 1, Strength 1, Defence 28, Ranged 1, Magic 45
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 168, Slash Defence Bonus: 189, Crush Defence Bonus: 85, Block Defence Bonus: 189, Accurate Defence Bonus: 44, Powerful Defence Bonus: 23, Long-Range Defence Bonus: 65, Empowered Defence Bonus: 159, Focused Attack Bonus: 86, Focused Defence Bonus: 185, Spell Max Hit: 87, Power rating (Normal Damage): 839, Protection rating (Normal Damage): 65
- Nơi xuất hiện: [Toxic Bog](areas.md#toxic-bog) (area)
- Passives:
  - **Poisonous**: +90% chance to ignore Poison; 50% gây Poison lên đối thủ (khi đánh trúng)
- Tiền rơi: 31–120 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Poisonous Stem](../items/README.md) | 6–15 | 499/500 | 100% | 99.8% |
| [Careful Extractor Gloves](../items/README.md) | 1 | 1/500 | 100% | 0.2% |

### Rainbow Slime

- Combat lv **28**, HP **140**, tốc độ đánh 2.2s, damage type Normal, element Water
- Max hit: Magic/Focused: 104
- Armour 0, Ward 0, Power rating 839, Protection rating 65
- Skill levels: Hitpoints 14, Attack 1, Strength 1, Defence 28, Ranged 1, Magic 45
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,200, Stab Defence Bonus: 168, Slash Defence Bonus: 189, Crush Defence Bonus: 85, Block Defence Bonus: 189, Accurate Defence Bonus: 44, Powerful Defence Bonus: 23, Long-Range Defence Bonus: 65, Empowered Defence Bonus: 159, Focused Attack Bonus: 86, Focused Defence Bonus: 185, Spell Max Hit: 85, Power rating (Normal Damage): 839, Protection rating (Normal Damage): 65
- Nơi xuất hiện: [Slime Forest](areas.md#slime-forest) (area)
- Passives:
  - **Slime**: gây Rejuvenate lên bản thân (đầu trận)
- Tiền rơi: 42–177 Gold Pieces
- Guaranteed drops: 6–10× [Slime](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Air Rune](../items/README.md) | 1–80 | 29/106 | 25% | 6.84% |
| [Water Rune](../items/README.md) | 1–80 | 24/106 | 25% | 5.66% |
| [Earth Rune](../items/README.md) | 1–80 | 18/106 | 25% | 4.245% |
| [Fire Rune](../items/README.md) | 1–80 | 12/106 | 25% | 2.83% |
| [Rainbow Slime](../items/README.md) | 1 | 12/106 | 25% | 2.83% |
| [Fire Wizard Robe](../items/README.md) | 1–3 | 6/106 | 25% | 1.415% |
| [Basic Wizard Mitts](../items/README.md) | 1 | 4/106 | 25% | 0.943% |
| [Rainbow Slime Coat](../items/README.md) | 1 | 1/106 | 25% | 0.236% |

### Bug Swarm

- Combat lv **32**, HP **120**, tốc độ đánh 2.2s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 99
- Armour 0, Ward 0, Power rating 949, Protection rating 74
- Skill levels: Hitpoints 12, Attack 1, Strength 1, Defence 32, Ranged 51, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,200, Stab Defence Bonus: 114, Slash Defence Bonus: 61, Crush Defence Bonus: 114, Block Defence Bonus: 88, Accurate Attack Bonus: 103, Accurate Defence Bonus: 194, Powerful Defence Bonus: 141, Long-Range Defence Bonus: 247, Empowered Defence Bonus: 474, Focused Defence Bonus: 430, Ranged Strength Bonus: 25, Power rating (Normal Damage): 949, Protection rating (Normal Damage): 74
- Nơi xuất hiện: [Green Mangroves](areas.md#green-mangroves) (area)
- Tiền rơi: 23–90 Gold Pieces
- Guaranteed drops: 5–10× [Bug Dust](../items/README.md)
- Drop table: _(không có)_

### Giant Hornet

- Combat lv **33**, HP **230**, tốc độ đánh 1.7s, damage type Normal, element Air
- Max hit: Ranged/Powerful: 131
- Armour 0, Ward 0, Power rating 956, Protection rating 91
- Skill levels: Hitpoints 23, Attack 1, Strength 1, Defence 33, Ranged 51, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 1,700, Stab Defence Bonus: 67, Slash Defence Bonus: 76, Crush Defence Bonus: 76, Block Defence Bonus: 100, Accurate Defence Bonus: 148, Powerful Attack Bonus: 124, Powerful Defence Bonus: 171, Long-Range Defence Bonus: 124, Empowered Defence Bonus: 380, Focused Defence Bonus: 420, Ranged Strength Bonus: 55, Power rating (Normal Damage): 956, Protection rating (Normal Damage): 91
- Nơi xuất hiện: [Stinging Nest](areas.md#stinging-nest) (area)
- Passives:
  - **Stinger**: 30% gây Sting lên đối thủ (khi đánh trúng)
- Tiền rơi: 55–235 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Stinger](../items/README.md) | 1 | 30/32 | 30% | 28.125% |
| [Silver Sapphire Ring](../items/README.md) | 1 | 1/32 | 30% | 0.938% |
| [Studded Leather Cowl](../items/README.md) | 1 | 1/32 | 30% | 0.938% |

### Angry Stonehopper

- Combat lv **35**, HP **250**, tốc độ đánh 2.8s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 135
- Armour 0, Ward 0, Power rating 1,020, Protection rating 96
- Skill levels: Hitpoints 25, Attack 41, Strength 41, Defence 35, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 2,800, Crush Attack Bonus: 62, Melee Strength Bonus: 80, Stab Defence Bonus: 81, Slash Defence Bonus: 26, Block Defence Bonus: 103, Crush Defence Bonus: 70, Accurate Defence Bonus: 26, Powerful Defence Bonus: 70, Long-Range Defence Bonus: 48, Empowered Defence Bonus: 17, Focused Defence Bonus: 52, Power rating (Normal Damage): 1,020, Protection rating (Normal Damage): 96
- Nơi xuất hiện: [Stonehopper Cave](dungeons.md#stonehopper-cave) (dungeon)
- Special attacks:
  - [Hop Kick](attacks.md#hop-kick) (75% mỗi lượt): 2× 80% normal damage (cách 150ms); on-hit: 20% Staggered (1 lượt) → mục tiêu
- Passives:
  - **Hopper**: 50% gây Haste (1 lượt) lên bản thân (khi tấn công); 50% gây Evasive (1 lượt) lên bản thân (khi tấn công)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Tainted Treant

- Combat lv **35**, HP **820**, tốc độ đánh 3.3s, damage type Normal, element Air
- Max hit: Magic/Focused: 179
- Armour 60, Ward 0, Power rating 1,024, Protection rating 437
- Skill levels: Hitpoints 82, Attack 1, Strength 1, Defence 35, Ranged 1, Magic 55
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 3,300, Focused Attack Bonus: 143, Stab Defence Bonus: 92, Slash Defence Bonus: 54, Block Defence Bonus: 97, Crush Defence Bonus: 75, Accurate Defence Bonus: 66, Powerful Defence Bonus: 61, Long-Range Defence Bonus: 70, Empowered Defence Bonus: 86, Focused Defence Bonus: 108, Armour: 60, Spell Max Hit: 140, Power rating (Normal Damage): 1,024, Protection rating (Normal Damage): 437
- Nơi xuất hiện: [Act 1 - Tree Trimming](areas.md#act-1-tree-trimming) (area)
- Special attacks:
  - [Twisted Entanglement](attacks.md#twisted-entanglement) (25% mỗi lượt): 100% normal damage; on-hit: Stun (1 lượt) → mục tiêu, Poison → mục tiêu
- Passives:
  - **Treant**: 10% gây Stun lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: 1× [Tainted Treant Cutting](../items/README.md)
- Drop table: _(không có)_

### Carrion Crow

- Combat lv **36**, HP **240**, tốc độ đánh 2.6s, damage type Normal, element Neutral
- Max hit: Ranged/Long-Range: 137
- Armour 0, Ward 0, Power rating 1,038, Protection rating 96
- Skill levels: Hitpoints 24, Attack 1, Strength 1, Defence 35, Ranged 56, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 73, Slash Defence Bonus: 58, Crush Defence Bonus: 83, Block Defence Bonus: 83, Accurate Defence Bonus: 159, Powerful Defence Bonus: 235, Long-Range Attack Bonus: 133, Long-Range Defence Bonus: 184, Empowered Defence Bonus: 451, Focused Defence Bonus: 408, Ranged Strength Bonus: 52, Power rating (Normal Damage): 1,038, Protection rating (Normal Damage): 96
- Nơi xuất hiện: [Toxic Bog](areas.md#toxic-bog) (area)
- Passives:
  - **Poisonous**: +90% chance to ignore Poison; 50% gây Poison lên đối thủ (khi đánh trúng)
- Tiền rơi: 39–150 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Feathers](../items/README.md) | 30–50 | 40/43 | 75% | 69.767% |
| [Nomel Herb Seed](../items/README.md) | 1 | 2/43 | 75% | 3.488% |
| [Oxilyme Herb Seed](../items/README.md) | 1–11 | 1/43 | 75% | 1.744% |

### Creeper Vines

- Combat lv **36**, HP **140**, tốc độ đánh 2.6s, damage type Normal, element Earth
- Max hit: Magic/Focused: 122
- Armour 0, Ward 0, Power rating 1,059, Protection rating 83
- Skill levels: Hitpoints 14, Attack 1, Strength 1, Defence 36, Ranged 1, Magic 57
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 166, Slash Defence Bonus: 186, Crush Defence Bonus: 84, Block Defence Bonus: 186, Accurate Defence Bonus: 43, Powerful Defence Bonus: 22, Long-Range Defence Bonus: 63, Empowered Defence Bonus: 156, Focused Attack Bonus: 90, Focused Defence Bonus: 181, Spell Max Hit: 95, Power rating (Normal Damage): 1,059, Protection rating (Normal Damage): 83
- Nơi xuất hiện: [Green Mangroves](areas.md#green-mangroves) (area)
- Passives:
  - **Ensnare**: 25% gây Ensnared (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 26–100 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Earth Rune](../items/README.md) | 5–10 | 30/63 | 65% | 30.952% |
| [Water Rune](../items/README.md) | 5–10 | 30/63 | 65% | 30.952% |
| [Earth Wizard Boots](../items/README.md) | 1–3 | 2/63 | 65% | 2.063% |
| [Ensnaring Boots](../items/README.md) | 1 | 1/63 | 65% | 1.032% |

### Murkwood Spider

- Combat lv **36**, HP **250**, tốc độ đánh 2.6s, damage type Normal, element Air
- Max hit: Melee/Stab: 111
- Armour 0, Ward 0, Power rating 1,063, Protection rating 99
- Skill levels: Hitpoints 25, Attack 43, Strength 43, Defence 36, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Attack Bonus: 68, Stab Defence Bonus: 145, Slash Defence Bonus: 162, Crush Defence Bonus: 84, Block Defence Bonus: 63, Accurate Defence Bonus: 104, Powerful Defence Bonus: 186, Long-Range Defence Bonus: 166, Empowered Defence Bonus: 118, Focused Defence Bonus: 50, Melee Strength Bonus: 50, Power rating (Normal Damage): 1,063, Protection rating (Normal Damage): 99
- Nơi xuất hiện: [Murkwoods](areas.md#murkwoods) (area), [Murkwood Lair](dungeons.md#murkwood-lair) (dungeon)
- Passives:
  - **Spider**: 30% gây Poison lên đối thủ (khi đánh trúng); 30% gây Ensnared (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 40–155 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Spider Silk](../items/README.md) | 4–8 | 230/290 | 50% | 39.655% |
| [Adamant Dagger](../items/README.md) | 1 | 50/290 | 50% | 8.621% |
| [Oxilyme Herb Seed](../items/README.md) | 1 | 10/290 | 50% | 1.724% |

### Treant

- Combat lv **36**, HP **250**, tốc độ đánh 3.1s, damage type Normal, element Earth
- Max hit: Ranged/Powerful: 94
- Armour 55, Ward 0, Power rating 1,059, Protection rating 99
- Skill levels: Hitpoints 25, Attack 1, Strength 1, Defence 36, Ranged 57, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 3,100, Stab Defence Bonus: 22, Slash Defence Bonus: 27, Crush Defence Bonus: 27, Block Defence Bonus: 38, Accurate Defence Bonus: 61, Powerful Attack Bonus: 113, Powerful Defence Bonus: 72, Long-Range Defence Bonus: 50, Empowered Defence Bonus: 163, Focused Defence Bonus: 181, Ranged Strength Bonus: 13, Armour: 55, Power rating (Normal Damage): 1,059, Protection rating (Normal Damage): 99
- Nơi xuất hiện: [Misty Thicket](areas.md#misty-thicket) (area)
- Passives:
  - **Treant**: 10% gây Stun lên đối thủ (khi đánh trúng)
- Tiền rơi: 40–155 Gold Pieces
- Guaranteed drops: 1× [Blessed Log](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Normal Log](../items/README.md) | 10–20 | 25/41 | 100% | 60.976% |
| [Stick](../items/README.md) | 20–40 | 15/41 | 100% | 36.585% |
| [Steel Helmet](../items/README.md) | 1 | 1/41 | 100% | 2.439% |

### Angry Wasp

- Combat lv **38**, HP **270**, tốc độ đánh 1.8s, damage type Normal, element Air
- Max hit: Melee/Stab: 147
- Armour 0, Ward 0, Power rating 1,095, Protection rating 104
- Skill levels: Hitpoints 27, Attack 44, Strength 44, Defence 38, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 1,800, Stab Attack Bonus: 85, Stab Defence Bonus: 197, Slash Defence Bonus: 219, Crush Defence Bonus: 116, Block Defence Bonus: 89, Accurate Defence Bonus: 143, Powerful Defence Bonus: 251, Long-Range Defence Bonus: 224, Empowered Defence Bonus: 164, Focused Defence Bonus: 73, Melee Strength Bonus: 85, Power rating (Normal Damage): 1,095, Protection rating (Normal Damage): 104
- Nơi xuất hiện: [Stinging Nest](areas.md#stinging-nest) (area)
- Passives:
  - **Stinger**: 30% gây Sting lên đối thủ (khi đánh trúng)
- Tiền rơi: 60–260 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Stinger](../items/README.md) | 1 | 12/21 | 75% | 42.857% |
| [Stinger Arrow](../items/README.md) | 5–10 | 8/21 | 75% | 28.571% |
| [Steel Dagger](../items/README.md) | 1 | 1/21 | 75% | 3.571% |

### Ringleader

- Combat lv **39**, HP **2,360**, tốc độ đánh 3.1s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 192
- Armour 0, Ward 0, Power rating 1,139, Protection rating 486
- Skill levels: Hitpoints 236, Attack 46, Strength 46, Defence 39, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,100, Crush Attack Bonus: 168, Melee Strength Bonus: 126, Stab Defence Bonus: 194, Slash Defence Bonus: 151, Block Defence Bonus: 211, Crush Defence Bonus: 185, Accurate Defence Bonus: 151, Powerful Defence Bonus: 185, Long-Range Defence Bonus: 168, Empowered Defence Bonus: 111, Focused Defence Bonus: 175, Power rating (Normal Damage): 1,139, Protection rating (Normal Damage): 486
- Nơi xuất hiện: [Act 1 - In the Thick of It](areas.md#act-1-in-the-thick-of-it) (area)
- Special attacks:
  - [Heavy Thump](attacks.md#heavy-thump) (25% mỗi lượt): 125% max hit; on-hit: 50% Stun (1 lượt) → mục tiêu
  - [Raging Thumps](attacks.md#raging-thumps) (20% mỗi lượt): 2× 100% normal damage (cách 500ms); on-hit: 25% Staggered (2 lượt) → mục tiêu, 15% Rage (1 stack) → bản thân
- Passives:
  - **Overwhelming Strength**: +30% of max hit as min hit
- Tiền rơi: –
- Guaranteed drops: 1× [Bruiser Belt](../items/README.md)
- Drop table: _(không có)_

### Dancing Cactus

- Combat lv **40**, HP **1,550**, tốc độ đánh 1.7s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 203
- Armour 0, Ward 0, Power rating 1,168, Protection rating 498
- Skill levels: Hitpoints 155, Attack 1, Strength 1, Defence 40, Ranged 63, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 1,700, Accurate Attack Bonus: 202, Ranged Strength Bonus: 95, Stab Defence Bonus: 164, Slash Defence Bonus: 147, Block Defence Bonus: 155, Crush Defence Bonus: 164, Accurate Defence Bonus: 190, Powerful Defence Bonus: 88, Long-Range Defence Bonus: 207, Empowered Defence Bonus: 198, Focused Defence Bonus: 195, Power rating (Normal Damage): 1,168, Protection rating (Normal Damage): 498
- Nơi xuất hiện: [Path to Melvor](areas.md#path-to-melvor) (area)
- Special attacks:
  - [Thorn Blast](attacks.md#thorn-blast) (25% mỗi lượt): 5× 40% normal damage (cách 150ms); on-hit: 75% Sting → mục tiêu
- Passives:
  - **Thorn Body**: +25% Attack damage reflect
- Tiền rơi: –
- Guaranteed drops: 1× [Thorned Buckle](../items/README.md)
- Drop table: _(không có)_

### Mangrove Caterpillar

- Combat lv **40**, HP **230**, tốc độ đánh 2.8s, damage type Normal, element Air
- Max hit: Melee/Block: 151
- Armour 0, Ward 0, Power rating 1,173, Protection rating 110
- Skill levels: Hitpoints 23, Attack 49, Strength 46, Defence 40, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 206, Slash Defence Bonus: 116, Crush Defence Bonus: 71, Block Attack Bonus: 74, Block Defence Bonus: 161, Accurate Defence Bonus: 184, Powerful Defence Bonus: 94, Long-Range Defence Bonus: 206, Empowered Defence Bonus: 57, Focused Defence Bonus: 132, Melee Strength Bonus: 85, Power rating (Normal Damage): 1,173, Protection rating (Normal Damage): 110
- Nơi xuất hiện: [Green Mangroves](areas.md#green-mangroves) (area)
- Tiền rơi: 37–145 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Banana](../items/README.md) | 1–3 | 600/1,646 | 25% | 9.113% |
| [Apple](../items/README.md) | 1–3 | 530/1,646 | 25% | 8.05% |
| [Empty Bird Nest](../items/README.md) | 1 | 510/1,646 | 25% | 7.746% |
| [Oak Tree Seed](../items/README.md) | 1 | 3/1,646 | 25% | 0.046% |
| [Willow Tree Seed](../items/README.md) | 1 | 2/1,646 | 25% | 0.03% |
| [Maple Tree Seed](../items/README.md) | 1 | 1/1,646 | 25% | 0.015% |

### Silkback Scarab

- Combat lv **40**, HP **300**, tốc độ đánh 3.1s, damage type Normal, element Neutral
- Max hit: Melee/Block: 189
- Armour 0, Ward 0, Power rating 1,164, Protection rating 127
- Skill levels: Hitpoints 30, Attack 47, Strength 47, Defence 40, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 3,100, Block Attack Bonus: 74, Melee Strength Bonus: 120, Stab Defence Bonus: 125, Slash Defence Bonus: 67, Block Defence Bonus: 96, Crush Defence Bonus: -37, Accurate Attack Bonus: 274, Powerful Defence Bonus: 23, Long-Range Attack Bonus: 306, Empowered Defence Bonus: 92, Focused Defence Bonus: 202, Power rating (Normal Damage): 1,164, Protection rating (Normal Damage): 127
- Nơi xuất hiện: [Act 2 - The Path to Melvor](areas.md#act-2-the-path-to-melvor) (area), [Silted Oasis](areas.md#silted-oasis) (area)
- Special attacks:
  - [Silk Reinforcement](attacks.md#silk-reinforcement) (25% mỗi lượt): 100% normal damage; pre-hit: Safety (2 lượt) → bản thân
- Passives:
  - **Silt Burns**: 30% gây Silt Burns lên đối thủ (khi tấn công)
- Tiền rơi: 54–224 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Pile of Silt](../items/README.md) | 50–100 | 299/745 | 100% | 40.134% |
| [Uncut Ruby](../items/README.md) | 2–5 | 200/745 | 100% | 26.846% |
| [Silver Ruby Ring](../items/README.md) | 1–3 | 100/745 | 100% | 13.423% |
| [Silver Ruby Amulet](../items/README.md) | 1–3 | 80/745 | 100% | 10.738% |
| [Silkback Fibre](../items/README.md) | 1 | 64/745 | 100% | 8.591% |
| [Scarab Charm](../items/README.md) | 1 | 2/745 | 100% | 0.268% |

### Will O Wisp

- Combat lv **41**, HP **300**, tốc độ đánh 2.6s, damage type Normal, element Fire
- Max hit: Magic/Focused: 133
- Armour 0, Ward 10, Power rating 1,203, Protection rating 131
- Skill levels: Hitpoints 30, Attack 1, Strength 1, Defence 41, Ranged 1, Magic 65
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 188, Slash Defence Bonus: 211, Crush Defence Bonus: 96, Block Defence Bonus: 211, Accurate Defence Bonus: 50, Powerful Defence Bonus: 27, Long-Range Defence Bonus: 73, Empowered Defence Bonus: 179, Focused Attack Bonus: 101, Focused Defence Bonus: 207, Maximum Ward: 10, Spell Max Hit: 100, Power rating (Normal Damage): 1,203, Protection rating (Normal Damage): 131
- Nơi xuất hiện: [Misty Thicket](areas.md#misty-thicket) (area)
- Passives:
  - **Burning Body**: 30% gây Burn lên đối thủ (khi đánh trúng); 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 46–180 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Ash](../items/README.md) | 5–10 | 20/21 | 50% | 47.619% |
| [Will o Wisp Lantern](../items/README.md) | 1 | 1/21 | 50% | 2.381% |

### Mature Stonehopper

- Combat lv **42**, HP **900**, tốc độ đánh 2.8s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 209
- Armour 0, Ward 0, Power rating 1,223, Protection rating 245
- Skill levels: Hitpoints 90, Attack 49, Strength 50, Defence 42, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 2,800, Crush Attack Bonus: 73, Melee Strength Bonus: 131, Stab Defence Bonus: 192, Slash Defence Bonus: 75, Block Defence Bonus: 239, Crush Defence Bonus: 169, Accurate Defence Bonus: 75, Powerful Defence Bonus: 169, Long-Range Defence Bonus: 122, Empowered Defence Bonus: 60, Focused Defence Bonus: 139, Power rating (Normal Damage): 1,223, Protection rating (Normal Damage): 245
- Nơi xuất hiện: [Stonehopper Cave](dungeons.md#stonehopper-cave) (dungeon)
- Special attacks:
  - [Hop Kick](attacks.md#hop-kick) (75% mỗi lượt): 2× 80% normal damage (cách 150ms); on-hit: 20% Staggered (1 lượt) → mục tiêu
  - [Heavy Kickback](attacks.md#heavy-kickback) (25% mỗi lượt): 100% max hit; on-hit: 30% Stun (2 lượt) → mục tiêu
- Passives:
  - **Hopper**: 50% gây Haste (1 lượt) lên bản thân (khi tấn công); 50% gây Evasive (1 lượt) lên bản thân (khi tấn công)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Siltspinner

- Combat lv **42**, HP **320**, tốc độ đánh 2.8s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 212
- Armour 0, Ward 0, Power rating 1,223, Protection rating 134
- Skill levels: Hitpoints 32, Attack 1, Strength 1, Defence 42, Ranged 66, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,800, Accurate Attack Bonus: 128, Stab Defence Bonus: 99, Slash Defence Bonus: 52, Block Defence Bonus: 75, Crush Defence Bonus: 99, Ranged Strength Bonus: 96, Accurate Defence Bonus: 169, Powerful Defence Bonus: 122, Long-Range Defence Bonus: 216, Empowered Defence Bonus: 414, Focused Defence Bonus: 374, Power rating (Normal Damage): 1,223, Protection rating (Normal Damage): 134
- Nơi xuất hiện: [Act 2 - The Path to Melvor](areas.md#act-2-the-path-to-melvor) (area), [Silted Oasis](areas.md#silted-oasis) (area)
- Special attacks:
  - [Silt Blast](attacks.md#silt-blast) (25% mỗi lượt): 4× 35% normal damage (cách 300ms); on-hit: 40% Silt Burns → mục tiêu
- Passives:
  - **Silt Burns**: 30% gây Silt Burns lên đối thủ (khi tấn công)
- Tiền rơi: 57–237 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Pile of Silt](../items/README.md) | 100–200 | 199/783 | 100% | 25.415% |
| [Steel Arrows](../items/README.md) | 10–30 | 180/783 | 100% | 22.989% |
| [Spider Silk](../items/README.md) | 10–30 | 150/783 | 100% | 19.157% |
| [Mithril Arrows](../items/README.md) | 10–30 | 120/783 | 100% | 15.326% |
| [Silt Webbing](../items/README.md) | 1 | 72/783 | 100% | 9.195% |
| [Adamant Arrows](../items/README.md) | 10–30 | 60/783 | 100% | 7.663% |
| [Siltspinner Coif](../items/README.md) | 1 | 2/783 | 100% | 0.255% |

### Toxic Razorfish

- Combat lv **42**, HP **300**, tốc độ đánh 2.4s, damage type Normal, element Water
- Max hit: Melee/Slash: 176
- Armour 0, Ward 0, Power rating 1,207, Protection rating 131
- Skill levels: Hitpoints 30, Attack 50, Strength 48, Defence 41, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Defence Bonus: 99, Slash Attack Bonus: 85, Slash Defence Bonus: 216, Crush Defence Bonus: 245, Block Defence Bonus: 227, Accurate Defence Bonus: 257, Powerful Defence Bonus: 157, Long-Range Defence Bonus: 303, Empowered Defence Bonus: 180, Focused Defence Bonus: 81, Melee Strength Bonus: 105, Power rating (Normal Damage): 1,207, Protection rating (Normal Damage): 131
- Nơi xuất hiện: [Toxic Bog](areas.md#toxic-bog) (area)
- Special attacks:
  - [Toxic Razors](attacks.md#toxic-razors) (20% mỗi lượt): 2× 70% normal damage (cách 300ms); on-hit: 30% Poison → mục tiêu
- Passives:
  - **Poisonous**: +90% chance to ignore Poison; 50% gây Poison lên đối thủ (khi đánh trúng)
- Tiền rơi: 46–180 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Raw Salmon](../items/README.md) | 1–3 | 30/59 | 55% | 27.966% |
| [Raw Trout](../items/README.md) | 1–3 | 20/59 | 55% | 18.644% |
| [Toxic Resin](../items/README.md) | 1 | 8/59 | 55% | 7.458% |
| [Toxic Razors Scimitar](../items/README.md) | 1 | 1/59 | 55% | 0.932% |

### Toxic Sludge

- Combat lv **42**, HP **270**, tốc độ đánh 2.8s, damage type Normal, element Water
- Max hit: Magic/Focused: 139
- Armour 0, Ward 0, Power rating 1,224, Protection rating 121
- Skill levels: Hitpoints 27, Attack 1, Strength 1, Defence 44, Ranged 1, Magic 65
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 197, Slash Defence Bonus: 221, Crush Defence Bonus: 101, Block Defence Bonus: 221, Accurate Defence Bonus: 53, Powerful Defence Bonus: 29, Long-Range Defence Bonus: 77, Empowered Defence Bonus: 187, Focused Attack Bonus: 103, Focused Defence Bonus: 216, Spell Max Hit: 105, Power rating (Normal Damage): 1,224, Protection rating (Normal Damage): 121
- Nơi xuất hiện: [Venom Pit](dungeons.md#venom-pit) (dungeon)
- Special attacks:
  - [Toxic Strikes](attacks.md#toxic-strikes) (20% mỗi lượt): 3× 45% normal damage (cách 400ms); on-hit: 50% Poison → mục tiêu
- Passives:
  - **Poisonous**: +90% chance to ignore Poison; 50% gây Poison lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Venomous Viper

- Combat lv **42**, HP **260**, tốc độ đánh 2.6s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 138
- Armour 0, Ward 0, Power rating 1,217, Protection rating 118
- Skill levels: Hitpoints 26, Attack 1, Strength 1, Defence 43, Ranged 65, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 100, Slash Defence Bonus: 52, Crush Defence Bonus: 100, Block Defence Bonus: 76, Accurate Attack Bonus: 128, Accurate Defence Bonus: 170, Powerful Defence Bonus: 123, Long-Range Defence Bonus: 218, Empowered Defence Bonus: 417, Focused Defence Bonus: 378, Ranged Strength Bonus: 40, Power rating (Normal Damage): 1,217, Protection rating (Normal Damage): 118
- Nơi xuất hiện: [Venom Pit](dungeons.md#venom-pit) (dungeon)
- Special attacks:
  - [Toxic Strikes](attacks.md#toxic-strikes) (20% mỗi lượt): 3× 45% normal damage (cách 400ms); on-hit: 50% Poison → mục tiêu
- Passives:
  - **Poisonous**: +90% chance to ignore Poison; 50% gây Poison lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Murkwood Trapper

- Combat lv **43**, HP **320**, tốc độ đánh 2.6s, damage type Normal, element Air
- Max hit: Melee/Stab: 127
- Armour 0, Ward 0, Power rating 1,232, Protection rating 134
- Skill levels: Hitpoints 32, Attack 50, Strength 50, Defence 42, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Attack Bonus: 78, Stab Defence Bonus: 170, Slash Defence Bonus: 188, Crush Defence Bonus: 99, Block Defence Bonus: 76, Accurate Defence Bonus: 123, Powerful Defence Bonus: 217, Long-Range Defence Bonus: 193, Empowered Defence Bonus: 139, Focused Defence Bonus: 60, Melee Strength Bonus: 53, Power rating (Normal Damage): 1,232, Protection rating (Normal Damage): 134
- Nơi xuất hiện: [Murkwoods](areas.md#murkwoods) (area)
- Special attacks:
  - [Silk Trap](attacks.md#silk-trap) (20% mỗi lượt): 100% normal damage; on-hit: Ensnared → mục tiêu
- Passives:
  - **Spider**: 30% gây Poison lên đối thủ (khi đánh trúng); 30% gây Ensnared (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 49–190 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Spider Silk](../items/README.md) | 5–10 | 120/141 | 65% | 55.319% |
| [Steel Boots](../items/README.md) | 1 | 12/141 | 65% | 5.532% |
| [Mithril Boots](../items/README.md) | 1 | 8/141 | 65% | 3.688% |
| [Spider Silk Boots](../items/README.md) | 1 | 1/141 | 65% | 0.461% |

### Poisonous Serpent

- Combat lv **43**, HP **300**, tốc độ đánh 2.6s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 150
- Armour 0, Ward 0, Power rating 1,258, Protection rating 143
- Skill levels: Hitpoints 30, Attack 1, Strength 1, Defence 45, Ranged 67, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 104, Slash Defence Bonus: 55, Crush Defence Bonus: 104, Block Defence Bonus: 79, Accurate Attack Bonus: 132, Accurate Defence Bonus: 177, Powerful Defence Bonus: 128, Long-Range Defence Bonus: 226, Empowered Defence Bonus: 434, Focused Defence Bonus: 393, Ranged Strength Bonus: 47, Power rating (Normal Damage): 1,258, Protection rating (Normal Damage): 143
- Nơi xuất hiện: [Venom Pit](dungeons.md#venom-pit) (dungeon)
- Special attacks:
  - [Toxic Strikes](attacks.md#toxic-strikes) (20% mỗi lượt): 3× 45% normal damage (cách 400ms); on-hit: 50% Poison → mục tiêu
- Passives:
  - **Poisonous**: +90% chance to ignore Poison; 50% gây Poison lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Royal Bee

- Combat lv **43**, HP **330**, tốc độ đánh 1.9s, damage type Normal, element Air
- Max hit: Magic/Empowered: 181
- Armour 0, Ward 0, Power rating 1,258, Protection rating 137
- Skill levels: Hitpoints 33, Attack 1, Strength 1, Defence 43, Ranged 1, Magic 68
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 1,900, Stab Defence Bonus: 286, Slash Defence Bonus: 256, Crush Defence Bonus: 286, Block Defence Bonus: 317, Accurate Defence Bonus: 73, Powerful Defence Bonus: 103, Long-Range Defence Bonus: 79, Empowered Attack Bonus: 126, Empowered Defence Bonus: 282, Focused Defence Bonus: 319, Spell Max Hit: 135, Power rating (Normal Damage): 1,258, Protection rating (Normal Damage): 137
- Nơi xuất hiện: [Stinging Nest](areas.md#stinging-nest) (area)
- Passives:
  - **Stinger**: 30% gây Sting lên đối thủ (khi đánh trúng)
- Tiền rơi: 69–299 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Honey](../items/README.md) | 5–10 | 999/2,099 | 100% | 47.594% |
| [Stinger](../items/README.md) | 1 | 650/2,099 | 100% | 30.967% |
| [Giant Honeycomb](../items/README.md) | 1–2 | 375/2,099 | 100% | 17.866% |
| [Royal Honey](../items/README.md) | 1 | 74/2,099 | 100% | 3.525% |
| [Marigold Seed](../items/README.md) | 1 | 1/2,099 | 100% | 0.048% |

### Kythiss, the Venom Queen

- Combat lv **44**, HP **820**, tốc độ đánh 2.8s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 191
- Armour 0, Ward 0, Power rating 1,285, Protection rating 558
- Skill levels: Hitpoints 82, Attack 1, Strength 1, Defence 45, Ranged 69, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 161, Slash Defence Bonus: 89, Crush Defence Bonus: 161, Block Defence Bonus: 125, Accurate Attack Bonus: 201, Accurate Defence Bonus: 269, Powerful Defence Bonus: 197, Long-Range Defence Bonus: 341, Empowered Defence Bonus: 655, Focused Defence Bonus: 594, Ranged Strength Bonus: 75, Power rating (Normal Damage): 1,285, Protection rating (Normal Damage): 558
- Nơi xuất hiện: [Venom Pit](dungeons.md#venom-pit) (dungeon)
- Special attacks:
  - [Toxic Strikes](attacks.md#toxic-strikes) (20% mỗi lượt): 3× 45% normal damage (cách 400ms); on-hit: 50% Poison → mục tiêu
  - [Poisonous Fangs](attacks.md#poisonous-fangs) (20% mỗi lượt): 100% normal damage; on-hit: Poison → mục tiêu
- Passives:
  - **Poisonous**: +90% chance to ignore Poison; 50% gây Poison lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Drake

- Combat lv **45**, HP **530**, tốc độ đánh 2.5s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 191
- Armour 0, Ward 0, Power rating 1,299, Protection rating 183
- Skill levels: Hitpoints 53, Attack 1, Strength 1, Defence 45, Ranged 70, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,500, Stab Defence Bonus: 95, Slash Defence Bonus: 108, Crush Defence Bonus: 108, Block Defence Bonus: 140, Accurate Defence Bonus: 203, Powerful Attack Bonus: 162, Powerful Defence Bonus: 234, Long-Range Defence Bonus: 171, Empowered Defence Bonus: 518, Focused Defence Bonus: 572, Ranged Strength Bonus: 73, Power rating (Normal Damage): 1,299, Protection rating (Normal Damage): 183
- Nơi xuất hiện: [Dragon's Pass](areas.md#dragon-s-pass) (area)
- Special attacks:
  - [Wing Bash](attacks.md#wing-bash) (20% mỗi lượt): 2× 80% normal damage (cách 400ms); on-hit: 10% Staggered (2 lượt) → mục tiêu
- Tiền rơi: 76–295 Gold Pieces
- Guaranteed drops: 1× [Small Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Topaz Bolts](../items/README.md) | 5–25 | 20/63 | 20% | 6.349% |
| [Steel Arrows](../items/README.md) | 5–25 | 20/63 | 20% | 6.349% |
| [Sapphire Bolts](../items/README.md) | 5–25 | 10/63 | 20% | 3.175% |
| [Mithril Arrows](../items/README.md) | 5–25 | 10/63 | 20% | 3.175% |
| [Adamant Arrows](../items/README.md) | 5–25 | 3/63 | 20% | 0.952% |

### Mangrove Mantis

- Combat lv **45**, HP **280**, tốc độ đánh 2.6s, damage type Normal, element Earth
- Max hit: Melee/Slash: 179
- Armour 0, Ward 0, Power rating 1,301, Protection rating 121
- Skill levels: Hitpoints 28, Attack 55, Strength 51, Defence 44, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 80, Slash Attack Bonus: 75, Slash Defence Bonus: 178, Crush Defence Bonus: 203, Block Defence Bonus: 188, Accurate Defence Bonus: 213, Powerful Defence Bonus: 129, Long-Range Defence Bonus: 252, Empowered Defence Bonus: 147, Focused Defence Bonus: 64, Melee Strength Bonus: 100, Power rating (Normal Damage): 1,301, Protection rating (Normal Damage): 121
- Nơi xuất hiện: [Green Mangroves](areas.md#green-mangroves) (area)
- Special attacks:
  - [Slicing Cuts](attacks.md#slicing-cuts) (20% mỗi lượt): 2× 60% normal damage (cách 250ms); on-hit: 30% Bleed → mục tiêu
- Passives:
  - **Sharp**: 5% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: 44–170 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Mithril Scimitar](../items/README.md) | 1 | 3/11 | 20% | 5.455% |
| [Mithril Defender](../items/README.md) | 1 | 3/11 | 20% | 5.455% |
| [Adamant Scimitar](../items/README.md) | 1 | 2/11 | 20% | 3.636% |
| [Adamant Defender](../items/README.md) | 1 | 2/11 | 20% | 3.636% |
| [Mantis Defender](../items/README.md) | 1 | 1/11 | 20% | 1.818% |

### Sea Griffin

- Combat lv **45**, HP **360**, tốc độ đánh 2.7s, damage type Normal, element Air
- Max hit: Ranged/Powerful: 225
- Armour 0, Ward 0, Power rating 1,299, Protection rating 143
- Skill levels: Hitpoints 36, Attack 1, Strength 1, Defence 45, Ranged 70, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,700, Powerful Attack Bonus: 135, Ranged Strength Bonus: 98, Stab Defence Bonus: 71, Slash Defence Bonus: 81, Block Defence Bonus: 106, Crush Defence Bonus: 81, Accurate Defence Bonus: 155, Powerful Defence Bonus: 180, Long-Range Defence Bonus: 131, Empowered Defence Bonus: 399, Focused Defence Bonus: 441, Power rating (Normal Damage): 1,299, Protection rating (Normal Damage): 143
- Nơi xuất hiện: [Act 2 - The Big City](areas.md#act-2-the-big-city) (area), [Sea Cliffside](areas.md#sea-cliffside) (area)
- Special attacks:
  - [Hasty Tailwind](attacks.md#hasty-tailwind) (25% mỗi lượt): 100% normal damage; pre-hit: Haste (2 lượt) → bản thân
- Passives:
  - **Wind Rider**: gây Wind Rider lên bản thân (khi tấn công)
- Tiền rơi: 63–263 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Raw Mackerel](../items/README.md) | 5–10 | 35/123 | 100% | 28.455% |
| [Ruby Bolts](../items/README.md) | 15–20 | 30/123 | 100% | 24.39% |
| [Sea Griffin Feather](../items/README.md) | 20–30 | 30/123 | 100% | 24.39% |
| [Ranged Potion P2-A](../items/README.md) | 30–60 | 20/123 | 100% | 16.26% |
| [Chainmail Body](../items/README.md) | 1 | 5/123 | 100% | 4.065% |
| [Adamant 2H Crossbow](../items/README.md) | 1 | 3/123 | 100% | 2.439% |

### Sentinel Minion

- Combat lv **45**, HP **500**, tốc độ đánh 3s, damage type Normal, element Neutral
- Max hit: Melee/Block: 217
- Armour 0, Ward 0, Power rating 1,290, Protection rating 183
- Skill levels: Hitpoints 50, Attack 52, Strength 52, Defence 45, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 3,000, Block Attack Bonus: 82, Melee Strength Bonus: 133, Stab Defence Bonus: 229, Slash Defence Bonus: 130, Block Defence Bonus: 180, Crush Defence Bonus: 81, Accurate Defence Bonus: 204, Powerful Defence Bonus: 105, Long-Range Defence Bonus: 229, Empowered Defence Bonus: 65, Focused Defence Bonus: 148, Power rating (Normal Damage): 1,290, Protection rating (Normal Damage): 183
- Nơi xuất hiện: [Abyssal Vault](dungeons.md#abyssal-vault) (dungeon)
- Special attacks:
  - [Coil Zaps](attacks.md#coil-zaps) (25% mỗi lượt): 3× 50% normal damage (cách 200ms); on-hit: 10% Stun (1 lượt) → mục tiêu
- Passives:
  - **Unwavering**: +100% chance to ignore Stun; +100% chance to ignore Staggered
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Sentinel Minion

- Combat lv **45**, HP **500**, tốc độ đánh 3s, damage type Normal, element Neutral
- Max hit: Ranged/Long-Range: 225
- Armour 0, Ward 0, Power rating 1,299, Protection rating 183
- Skill levels: Hitpoints 50, Attack 1, Strength 1, Defence 45, Ranged 70, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 3,000, Long-Range Attack Bonus: 135, Stab Defence Bonus: 71, Slash Defence Bonus: 56, Block Defence Bonus: 81, Crush Defence Bonus: 81, Ranged Strength Bonus: 98, Accurate Defence Bonus: 155, Powerful Defence Bonus: 230, Long-Range Defence Bonus: 180, Empowered Defence Bonus: 441, Focused Defence Bonus: 399, Power rating (Normal Damage): 1,299, Protection rating (Normal Damage): 183
- Nơi xuất hiện: [Abyssal Vault](dungeons.md#abyssal-vault) (dungeon)
- Special attacks:
  - [Coil Zaps](attacks.md#coil-zaps) (25% mỗi lượt): 3× 50% normal damage (cách 200ms); on-hit: 10% Stun (1 lượt) → mục tiêu
- Passives:
  - **Unwavering**: +100% chance to ignore Stun; +100% chance to ignore Staggered
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Sentinel Minion

- Combat lv **45**, HP **500**, tốc độ đánh 3s, damage type Normal, element Air
- Max hit: Magic/Focused: 241
- Armour 0, Ward 0, Power rating 1,299, Protection rating 183
- Skill levels: Hitpoints 50, Attack 1, Strength 1, Defence 45, Ranged 1, Magic 70
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 3,000, Focused Attack Bonus: 109, Stab Defence Bonus: 205, Slash Defence Bonus: 230, Block Defence Bonus: 230, Crush Defence Bonus: 106, Accurate Defence Bonus: 56, Powerful Defence Bonus: 31, Long-Range Defence Bonus: 81, Empowered Defence Bonus: 195, Focused Defence Bonus: 225, Spell Max Hit: 178, Power rating (Normal Damage): 1,299, Protection rating (Normal Damage): 183
- Nơi xuất hiện: [Abyssal Vault](dungeons.md#abyssal-vault) (dungeon)
- Special attacks:
  - [Coil Zaps](attacks.md#coil-zaps) (25% mỗi lượt): 3× 50% normal damage (cách 200ms); on-hit: 10% Stun (1 lượt) → mục tiêu
- Passives:
  - **Unwavering**: +100% chance to ignore Stun; +100% chance to ignore Staggered
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Spitterfish

- Combat lv **45**, HP **250**, tốc độ đánh 2.3s, damage type Normal, element Water
- Max hit: Ranged/Accurate: 204
- Armour 0, Ward 7, Power rating 1,299, Protection rating 123
- Skill levels: Hitpoints 25, Attack 1, Strength 1, Defence 45, Ranged 70, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,300, Accurate Attack Bonus: 135, Stab Defence Bonus: 106, Slash Defence Bonus: 56, Block Defence Bonus: 81, Crush Defence Bonus: 106, Ranged Strength Bonus: 83, Accurate Defence Bonus: 180, Powerful Defence Bonus: 131, Long-Range Defence Bonus: 230, Empowered Defence Bonus: 441, Focused Defence Bonus: 399, Maximum Ward: 7, Power rating (Normal Damage): 1,299, Protection rating (Normal Damage): 123
- Nơi xuất hiện: [Crescent Lake](areas.md#crescent-lake) (area)
- Special attacks:
  - [Water Stream](attacks.md#water-stream) (25% mỗi lượt): 5× 30% normal damage (cách 250ms); on-hit: 10% Slowed (2 lượt) → mục tiêu
- Tiền rơi: 40–155 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Nightreed Seed](../items/README.md) | 1 | 22/25 | 30% | 26.4% |
| [Nightreed](../items/README.md) | 10–20 | 1/25 | 30% | 1.2% |
| [Raw Trout](../items/README.md) | 4–6 | 1/25 | 30% | 1.2% |
| [Ruby Bolts](../items/README.md) | 10–20 | 1/25 | 30% | 1.2% |

### Toxic Moth

- Combat lv **45**, HP **350**, tốc độ đánh 2.8s, damage type Normal, element Air
- Max hit: Magic/Focused: 151
- Armour 0, Ward 0, Power rating 1,292, Protection rating 140
- Skill levels: Hitpoints 35, Attack 1, Strength 1, Defence 44, Ranged 1, Magic 70
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 262, Slash Defence Bonus: 294, Crush Defence Bonus: 138, Block Defence Bonus: 294, Accurate Defence Bonus: 75, Powerful Defence Bonus: 44, Long-Range Defence Bonus: 106, Empowered Defence Bonus: 251, Focused Attack Bonus: 129, Focused Defence Bonus: 289, Spell Max Hit: 112, Power rating (Normal Damage): 1,292, Protection rating (Normal Damage): 140
- Nơi xuất hiện: [Toxic Bog](areas.md#toxic-bog) (area)
- Special attacks:
  - [Toxic Powder](attacks.md#toxic-powder) (20% mỗi lượt): 3× 60% normal damage (cách 400ms); on-hit: 30% Poison → mục tiêu
- Passives:
  - **Poisonous**: +90% chance to ignore Poison; 50% gây Poison lên đối thủ (khi đánh trúng)
- Tiền rơi: 53–205 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Chaos Rune](../items/README.md) | 1–15 | 30/51 | 55% | 32.353% |
| [Death Rune](../items/README.md) | 1–10 | 20/51 | 55% | 21.569% |
| [Toxic Powder Wand](../items/README.md) | 1 | 1/51 | 55% | 1.078% |

### Oak Treant

- Combat lv **46**, HP **360**, tốc độ đánh 3.1s, damage type Normal, element Earth
- Max hit: Melee/Block: 133
- Armour 65, Ward 0, Power rating 1,335, Protection rating 143
- Skill levels: Hitpoints 36, Attack 54, Strength 55, Defence 45, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 3,100, Stab Defence Bonus: 119, Slash Defence Bonus: 64, Crush Defence Bonus: 36, Block Attack Bonus: 84, Block Defence Bonus: 91, Accurate Defence Bonus: 105, Powerful Defence Bonus: 50, Long-Range Defence Bonus: 119, Empowered Defence Bonus: 26, Focused Defence Bonus: 71, Melee Strength Bonus: 50, Armour: 65, Power rating (Normal Damage): 1,335, Protection rating (Normal Damage): 143
- Nơi xuất hiện: [Misty Thicket](areas.md#misty-thicket) (area)
- Special attacks:
  - [Crushing Branches](attacks.md#crushing-branches) (20% mỗi lượt): 2× 80% normal damage (cách 400ms); on-hit: 20% Stun → mục tiêu
- Passives:
  - **Treant**: 10% gây Stun lên đối thủ (khi đánh trúng)
- Tiền rơi: 54–210 Gold Pieces
- Guaranteed drops: 1× [Blessed Oak Log](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Oak Log](../items/README.md) | 15–30 | 300/604 | 60% | 29.801% |
| [Ambervine Leaf](../items/README.md) | 25–50 | 150/604 | 60% | 14.901% |
| [Stick](../items/README.md) | 60–100 | 150/604 | 60% | 14.901% |
| [Treesprout Boots](../items/README.md) | 1 | 3/604 | 60% | 0.298% |
| [Oak Tree Seed](../items/README.md) | 1 | 1/604 | 60% | 0.099% |

### Murkwood Spinner

- Combat lv **47**, HP **380**, tốc độ đánh 2.6s, damage type Normal, element Air
- Max hit: Ranged/Long-Range: 138
- Armour 0, Ward 0, Power rating 1,368, Protection rating 170
- Skill levels: Hitpoints 38, Attack 1, Strength 1, Defence 47, Ranged 74, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 75, Slash Defence Bonus: 59, Crush Defence Bonus: 85, Block Defence Bonus: 85, Accurate Defence Bonus: 163, Powerful Defence Bonus: 241, Long-Range Attack Bonus: 141, Long-Range Defence Bonus: 189, Empowered Defence Bonus: 463, Focused Defence Bonus: 419, Ranged Strength Bonus: 30, Power rating (Normal Damage): 1,368, Protection rating (Normal Damage): 170
- Nơi xuất hiện: [Murkwoods](areas.md#murkwoods) (area), [Murkwood Lair](dungeons.md#murkwood-lair) (dungeon)
- Special attacks:
  - [Silk Cocoon](attacks.md#silk-cocoon) (20% mỗi lượt): 3× 50% normal damage (cách 300ms); on-hit: Ensnared → mục tiêu
- Passives:
  - **Spider**: 30% gây Poison lên đối thủ (khi đánh trúng); 30% gây Ensnared (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 57–220 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Spider Silk](../items/README.md) | 6–12 | 40/46 | 65% | 56.522% |
| [Studded Leather Vambraces](../items/README.md) | 1 | 5/46 | 65% | 7.065% |
| [Spider Silk Vambraces](../items/README.md) | 1 | 1/46 | 65% | 1.413% |

### Silt Scuttler

- Combat lv **47**, HP **380**, tốc độ đánh 3.2s, damage type Normal, element Neutral
- Max hit: Melee/Block: 223
- Armour 0, Ward 0, Power rating 1,358, Protection rating 170
- Skill levels: Hitpoints 38, Attack 55, Strength 55, Defence 47, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 3,200, Block Attack Bonus: 86, Melee Strength Bonus: 130, Stab Defence Bonus: 240, Slash Defence Bonus: 137, Block Defence Bonus: 189, Crush Defence Bonus: 85, Accurate Defence Bonus: 214, Powerful Defence Bonus: 111, Long-Range Defence Bonus: 240, Empowered Defence Bonus: 69, Focused Defence Bonus: 156, Power rating (Normal Damage): 1,358, Protection rating (Normal Damage): 170
- Nơi xuất hiện: [Silted Oasis](areas.md#silted-oasis) (area)
- Special attacks:
  - [Silt Scuttle](attacks.md#silt-scuttle) (25% mỗi lượt): 100% normal damage; pre-hit: Evasive (1 lượt) → bản thân; on-hit: Ambush → mục tiêu
- Passives:
  - **Silt Burns**: 30% gây Silt Burns lên đối thủ (khi tấn công)
- Tiền rơi: 66–276 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Pile of Silt](../items/README.md) | 80–150 | 299/681 | 100% | 43.906% |
| [Steel Shield](../items/README.md) | 1–2 | 200/681 | 100% | 29.369% |
| [Mithril Shield](../items/README.md) | 1–2 | 120/681 | 100% | 17.621% |
| [Adamant Shield](../items/README.md) | 1–2 | 60/681 | 100% | 8.811% |
| [Silt Shell Shield](../items/README.md) | 1 | 2/681 | 100% | 0.294% |

### Sailfish

- Combat lv **48**, HP **280**, tốc độ đánh 2.3s, damage type Normal, element Water
- Max hit: Melee/Slash: 206
- Armour 0, Ward 8, Power rating 1,393, Protection rating 131
- Skill levels: Hitpoints 28, Attack 57, Strength 56, Defence 48, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,300, Slash Attack Bonus: 82, Stab Defence Bonus: 87, Slash Defence Bonus: 193, Block Defence Bonus: 204, Crush Defence Bonus: 219, Accurate Defence Bonus: 230, Powerful Defence Bonus: 140, Long-Range Defence Bonus: 272, Empowered Defence Bonus: 160, Focused Defence Bonus: 71, Melee Strength Bonus: 113, Maximum Ward: 8, Power rating (Normal Damage): 1,393, Protection rating (Normal Damage): 131
- Nơi xuất hiện: [Crescent Lake](areas.md#crescent-lake) (area)
- Special attacks:
  - [Slicing Fins](attacks.md#slicing-fins) (25% mỗi lượt): 2× 75% normal damage (cách 300ms); on-hit: Evasive (2 lượt) → bản thân
- Tiền rơi: 44–170 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Feathers](../items/README.md) | 25–50 | 8/18 | 30% | 13.333% |
| [Nightreed Seed](../items/README.md) | 1 | 4/18 | 30% | 6.667% |
| [Nightreed](../items/README.md) | 10–20 | 4/18 | 30% | 6.667% |
| [Mithril Scimitar](../items/README.md) | 1 | 1/18 | 30% | 1.667% |
| [Raw Salmon](../items/README.md) | 10–20 | 1/18 | 30% | 1.667% |

### Arcane Sentinel

- Combat lv **50**, HP **1,100**, tốc độ đánh 3s, damage type Normal, element Air
- Max hit: Magic/Focused: 172
- Armour 0, Ward 20, Power rating 1,443, Protection rating 619
- Skill levels: Hitpoints 110, Attack 1, Strength 1, Defence 50, Ranged 1, Magic 78
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 3,000, Focused Attack Bonus: 198, Stab Defence Bonus: 481, Slash Defence Bonus: 501, Block Defence Bonus: 501, Crush Defence Bonus: 160, Accurate Defence Bonus: 361, Powerful Defence Bonus: 341, Long-Range Defence Bonus: 381, Empowered Defence Bonus: 455, Focused Defence Bonus: 461, Maximum Ward: 20, Spell Max Hit: 124, Power rating (Normal Damage): 1,443, Protection rating (Normal Damage): 619
- Nơi xuất hiện: [Abyssal Vault](dungeons.md#abyssal-vault) (dungeon)
- Special attacks:
  - [Lightning Blast](attacks.md#lightning-blast) (30% mỗi lượt): 100% normal damage; 125% max hit (cách 1800ms); on-hit: 50% Stun (1 lượt) → mục tiêu
- Passives:
  - **Shock Trap**: 25% gây Stun (1 lượt) lên đối thủ (khi bị đánh trúng); 25% gây Ensnared (1 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Plaguewing

- Combat lv **50**, HP **420**, tốc độ đánh 2.4s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 199
- Armour 0, Ward 0, Power rating 1,436, Protection rating 177
- Skill levels: Hitpoints 42, Attack 1, Strength 1, Defence 49, Ranged 78, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Defence Bonus: 154, Slash Defence Bonus: 85, Crush Defence Bonus: 154, Block Defence Bonus: 120, Accurate Attack Bonus: 176, Accurate Defence Bonus: 258, Powerful Defence Bonus: 189, Long-Range Defence Bonus: 327, Empowered Defence Bonus: 627, Focused Defence Bonus: 569, Ranged Strength Bonus: 67, Power rating (Normal Damage): 1,436, Protection rating (Normal Damage): 177
- Nơi xuất hiện: [Toxic Bog](areas.md#toxic-bog) (area)
- Special attacks:
  - [Infectious](attacks.md#infectious) (20% mỗi lượt): 2× 75% max hit (cách 500ms); on-hit: 10% Sting → mục tiêu, 10% Poison → mục tiêu
- Passives:
  - **Poisonous**: +90% chance to ignore Poison; 50% gây Poison lên đối thủ (khi đánh trúng)
- Tiền rơi: 62–240 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Sapphire Bolts](../items/README.md) | 5–15 | 35/81 | 35% | 15.123% |
| [Plaguewing Heart](../items/README.md) | 1 | 20/81 | 35% | 8.642% |
| [Poison Pod](../items/README.md) | 8–16 | 20/81 | 35% | 8.642% |
| [Amulet of Ranged](../items/README.md) | 2 | 5/81 | 35% | 2.16% |
| [Infectious 2H Crossbow](../items/README.md) | 1 | 1/81 | 35% | 0.432% |

### Spirit Stag

- Combat lv **50**, HP **370**, tốc độ đánh 2.7s, damage type Normal, element Neutral
- Max hit: Melee/Stab: 172
- Armour 0, Ward 10, Power rating 1,436, Protection rating 156
- Skill levels: Hitpoints 37, Attack 59, Strength 58, Defence 49, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Attack Bonus: 89, Stab Defence Bonus: 198, Slash Defence Bonus: 220, Crush Defence Bonus: 117, Block Defence Bonus: 90, Accurate Defence Bonus: 144, Powerful Defence Bonus: 252, Long-Range Defence Bonus: 225, Empowered Defence Bonus: 164, Focused Defence Bonus: 73, Melee Strength Bonus: 79, Maximum Ward: 10, Power rating (Normal Damage): 1,436, Protection rating (Normal Damage): 156
- Nơi xuất hiện: [Misty Thicket](areas.md#misty-thicket) (area)
- Special attacks:
  - [Vanish](attacks.md#vanish) (20% mỗi lượt): 100% normal damage; on-hit: Evasive → bản thân
- Passives:
  - **Spirit**: 30% gây Evasive lên bản thân (khi bị đánh trúng)
- Tiền rơi: 62–240 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Leather](../items/README.md) | 25–50 | 18/33 | 40% | 21.818% |
| [Adamant Defender](../items/README.md) | 1 | 7/33 | 40% | 8.485% |
| [Nomel Herb Seed](../items/README.md) | 1 | 4/33 | 40% | 4.848% |
| [Sapphire](../items/README.md) | 50–100 | 3/33 | 40% | 3.636% |
| [Spirit Stag Helmet](../items/README.md) | 1 | 1/33 | 40% | 1.212% |

### Wolf

- Combat lv **50**, HP **360**, tốc độ đánh 2.4s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 159
- Armour 0, Ward 0, Power rating 1,436, Protection rating 156
- Skill levels: Hitpoints 36, Attack 59, Strength 58, Defence 49, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Defence Bonus: 90, Slash Attack Bonus: 84, Slash Defence Bonus: 198, Crush Defence Bonus: 225, Block Defence Bonus: 209, Accurate Defence Bonus: 236, Powerful Defence Bonus: 144, Long-Range Defence Bonus: 279, Empowered Defence Bonus: 164, Focused Defence Bonus: 73, Melee Strength Bonus: 68, Lifesteal: 0.1, Power rating (Normal Damage): 1,436, Protection rating (Normal Damage): 156
- Nơi xuất hiện: [Towering Divide](areas.md#towering-divide) (area)
- Special attacks:
  - [Feral Bite](attacks.md#feral-bite) (20% mỗi lượt): 100% normal damage; on-hit: 50% Bleed → mục tiêu
- Passives:
  - **Bleed Strike**: 25% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: 54–210 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Raw Beef](../items/README.md) | 1 | 250/433 | 100% | 57.737% |
| [Wolf Fur](../items/README.md) | 15–30 | 100/433 | 100% | 23.095% |
| [Wolf Fang](../items/README.md) | 20–40 | 50/433 | 100% | 11.547% |
| [Adamant Scimitar](../items/README.md) | 1 | 30/433 | 100% | 6.928% |
| [Bleed Avoidance Ring](../items/README.md) | 1 | 3/433 | 100% | 0.693% |

### Nightfang Fish

- Combat lv **51**, HP **330**, tốc độ đánh 2.4s, damage type Normal, element Water
- Max hit: Melee/Stab: 243
- Armour 0, Ward 9, Power rating 1,477, Protection rating 162
- Skill levels: Hitpoints 33, Attack 61, Strength 59, Defence 51, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Attack Bonus: 91, Stab Defence Bonus: 205, Slash Defence Bonus: 227, Block Defence Bonus: 93, Crush Defence Bonus: 121, Accurate Defence Bonus: 149, Powerful Defence Bonus: 261, Long-Range Defence Bonus: 233, Empowered Defence Bonus: 170, Focused Defence Bonus: 76, Melee Strength Bonus: 137, Maximum Ward: 9, Power rating (Normal Damage): 1,477, Protection rating (Normal Damage): 162
- Nơi xuất hiện: [Crescent Lake](areas.md#crescent-lake) (area)
- Special attacks:
  - [Nightfang](attacks.md#nightfang) (25% mỗi lượt): 75% max hit
- Tiền rơi: 50–195 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Nightreed Seed](../items/README.md) | 1 | 19/61 | 30% | 9.344% |
| [Nightreed](../items/README.md) | 15–20 | 19/61 | 30% | 9.344% |
| [Steel Dagger](../items/README.md) | 1 | 15/61 | 30% | 7.377% |
| [Mithril Dagger](../items/README.md) | 1 | 7/61 | 30% | 3.443% |
| [Nightfang Dagger](../items/README.md) | 1 | 1/61 | 30% | 0.492% |

### Wyvern

- Combat lv **51**, HP **650**, tốc độ đánh 2.6s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 188
- Armour 0, Ward 0, Power rating 1,457, Protection rating 233
- Skill levels: Hitpoints 65, Attack 60, Strength 57, Defence 52, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 303, Slash Defence Bonus: 124, Crush Attack Bonus: 102, Crush Defence Bonus: 267, Block Defence Bonus: 375, Accurate Defence Bonus: 124, Powerful Defence Bonus: 267, Long-Range Defence Bonus: 196, Empowered Defence Bonus: 103, Focused Defence Bonus: 225, Melee Strength Bonus: 95, Power rating (Normal Damage): 1,457, Protection rating (Normal Damage): 233
- Nơi xuất hiện: [Dragon's Pass](areas.md#dragon-s-pass) (area)
- Special attacks:
  - [Staggering Lash](attacks.md#staggering-lash) (20% mỗi lượt): 140% normal damage; on-hit: 20% Staggered (2 lượt) → mục tiêu
- Passives:
  - **Wyvern**: 5% gây Staggered (2 lượt) lên đối thủ (khi đánh trúng); gây Guarded (1 lượt) lên bản thân (khi bị đánh trúng)
- Tiền rơi: 92–355 Gold Pieces
- Guaranteed drops: 1× [Small Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Wyvern Horn](../items/README.md) | 6–12 | 235/308 | 100% | 76.299% |
| [Adamant 2H Sword](../items/README.md) | 1 | 25/308 | 100% | 8.117% |
| [Adamant Platelegs](../items/README.md) | 1 | 20/308 | 100% | 6.494% |
| [Amulet of Melee](../items/README.md) | 1–3 | 15/308 | 100% | 4.87% |
| [Adamant Helmet](../items/README.md) | 1 | 12/308 | 100% | 3.896% |
| [Staggering Lash Greatsword](../items/README.md) | 1 | 1/308 | 100% | 0.325% |

### Harpy

- Combat lv **52**, HP **450**, tốc độ đánh 2.2s, damage type Normal, element Neutral
- Max hit: Ranged/Long-Range: 194
- Armour 0, Ward 0, Power rating 1,491, Protection rating 184
- Skill levels: Hitpoints 45, Attack 1, Strength 1, Defence 51, Ranged 81, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,200, Stab Defence Bonus: 83, Slash Defence Bonus: 66, Crush Defence Bonus: 94, Block Defence Bonus: 94, Accurate Defence Bonus: 178, Powerful Defence Bonus: 262, Long-Range Attack Bonus: 152, Long-Range Defence Bonus: 206, Empowered Defence Bonus: 503, Focused Defence Bonus: 456, Ranged Strength Bonus: 60, Power rating (Normal Damage): 1,491, Protection rating (Normal Damage): 184
- Nơi xuất hiện: [Towering Divide](areas.md#towering-divide) (area)
- Special attacks:
  - [Rapid Dive](attacks.md#rapid-dive) (20% mỗi lượt): 100% normal damage; on-hit: Haste → bản thân
- Tiền rơi: 66–255 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Harpy Feather](../items/README.md) | 40–80 | 32/93 | 50% | 17.204% |
| [Adamant Arrows](../items/README.md) | 10–20 | 25/93 | 50% | 13.441% |
| [Chainmail Boots](../items/README.md) | 1 | 25/93 | 50% | 13.441% |
| [Elk Leather Chaps](../items/README.md) | 1 | 8/93 | 50% | 4.301% |
| [Sporlyle Herb Seed](../items/README.md) | 1–3 | 2/93 | 50% | 1.075% |
| [Harpy Boots](../items/README.md) | 1 | 1/93 | 50% | 0.538% |

### Silt Mosquito

- Combat lv **52**, HP **280**, tốc độ đánh 2.2s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 253
- Armour 0, Ward 0, Power rating 1,484, Protection rating 142
- Skill levels: Hitpoints 28, Attack 1, Strength 1, Defence 52, Ranged 80, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,200, Accurate Attack Bonus: 152, Ranged Strength Bonus: 100, Stab Defence Bonus: 253, Slash Defence Bonus: 144, Block Defence Bonus: 199, Crush Defence Bonus: 253, Accurate Defence Bonus: 416, Powerful Defence Bonus: 307, Long-Range Defence Bonus: 524, Empowered Defence Bonus: 1,007, Focused Defence Bonus: 914, Lifesteal: 0.02, Power rating (Normal Damage): 1,484, Protection rating (Normal Damage): 142
- Nơi xuất hiện: [Silted Oasis](areas.md#silted-oasis) (area)
- Special attacks:
  - [Stinging Drain](attacks.md#stinging-drain) (25% mỗi lượt): 100% normal damage; pre-hit: Drain (1 lượt) → bản thân; on-hit: 50% Sting → mục tiêu
- Passives:
  - **Silt Burns**: 30% gây Silt Burns lên đối thủ (khi tấn công)
- Tiền rơi: 52–212 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Pile of Silt](../items/README.md) | 80–150 | 5/16 | 100% | 31.25% |
| [Bug Dust](../items/README.md) | 30–60 | 4/16 | 100% | 25% |
| [Adamant Javelin](../items/README.md) | 15–30 | 3/16 | 100% | 18.75% |
| [Resilience Potion P2-A](../items/README.md) | 35–70 | 2/16 | 100% | 12.5% |
| [Silt Javelin](../items/README.md) | 35–70 | 2/16 | 100% | 12.5% |

### Murkwood Broodlings

- Combat lv **53**, HP **460**, tốc độ đánh 2.4s, damage type Normal, element Air
- Max hit: Melee/Stab: 176
- Armour 0, Ward 0, Power rating 1,521, Protection rating 188
- Skill levels: Hitpoints 46, Attack 65, Strength 59, Defence 52, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Attack Bonus: 92, Stab Defence Bonus: 210, Slash Defence Bonus: 233, Crush Defence Bonus: 124, Block Defence Bonus: 96, Accurate Defence Bonus: 153, Powerful Defence Bonus: 267, Long-Range Defence Bonus: 239, Empowered Defence Bonus: 175, Focused Defence Bonus: 78, Melee Strength Bonus: 80, Power rating (Normal Damage): 1,521, Protection rating (Normal Damage): 188
- Nơi xuất hiện: [Murkwoods](areas.md#murkwoods) (area)
- Special attacks:
  - [Broodling Swarm](attacks.md#broodling-swarm) (20% mỗi lượt): 6× 30% normal damage (cách 200ms); on-hit: 30% Poison → mục tiêu
- Passives:
  - **Spider**: 30% gây Poison lên đối thủ (khi đánh trúng); 30% gây Ensnared (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 67–260 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Broodling Egg](../items/README.md) | 5–10 | 1/1 | 100% | 100% |

### Sea Pelican

- Combat lv **53**, HP **400**, tốc độ đánh 2.9s, damage type Normal, element Neutral
- Max hit: Melee/Block: 276
- Armour 0, Ward 0, Power rating 1,528, Protection rating 191
- Skill levels: Hitpoints 40, Attack 62, Strength 62, Defence 53, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 2,900, Block Attack Bonus: 95, Melee Strength Bonus: 156, Stab Defence Bonus: 1,336, Slash Defence Bonus: 794, Block Defence Bonus: 1,065, Crush Defence Bonus: 523, Accurate Defence Bonus: 1,200, Powerful Defence Bonus: 659, Long-Range Defence Bonus: 1,336, Empowered Defence Bonus: 452, Focused Defence Bonus: 923, Power rating (Normal Damage): 1,528, Protection rating (Normal Damage): 191
- Nơi xuất hiện: [Sea Cliffside](areas.md#sea-cliffside) (area)
- Special attacks:
  - [Dive](attacks.md#dive) (25% mỗi lượt): 100% normal damage; 100% max hit (cách 1800ms); pre-hit: Vanished (1 lượt) → bản thân
- Passives:
  - **Wind Rider**: gây Wind Rider lên bản thân (khi tấn công)
- Tiền rơi: 75–320 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Feathers](../items/README.md) | 80–160 | 150/402 | 100% | 37.313% |
| [Raw Mackerel](../items/README.md) | 7–14 | 100/402 | 100% | 24.876% |
| [Fishing Potion P2-A](../items/README.md) | 15–30 | 100/402 | 100% | 24.876% |
| [Raw Cod](../items/README.md) | 3–6 | 50/402 | 100% | 12.438% |
| [Adamant Sword](../items/README.md) | 1–3 | 1/402 | 100% | 0.249% |
| [Adamant Platebody](../items/README.md) | 1–3 | 1/402 | 100% | 0.249% |

### Culfish

- Combat lv **54**, HP **350**, tốc độ đánh 2.5s, damage type Normal, element Water
- Max hit: Magic/Focused: 240
- Armour 0, Ward 10, Power rating 1,553, Protection rating 171
- Skill levels: Hitpoints 35, Attack 1, Strength 1, Defence 54, Ranged 1, Magic 84
- Stances: Focused (weight 128)
- Stats thô: Turn Interval: 2,500, Focused Attack Bonus: 128, Stab Defence Bonus: 248, Slash Defence Bonus: 275, Block Defence Bonus: 275, Crush Defence Bonus: 128, Accurate Defence Bonus: 70, Powerful Defence Bonus: 40, Long-Range Defence Bonus: 99, Empowered Defence Bonus: 234, Focused Defence Bonus: 271, Spell Max Hit: 169, Maximum Ward: 10, Power rating (Normal Damage): 1,553, Protection rating (Normal Damage): 171
- Nơi xuất hiện: [Crescent Lake](areas.md#crescent-lake) (area)
- Special attacks:
  - [Sleepy Escape](attacks.md#sleepy-escape) (25% mỗi lượt): 100% normal damage; on-hit: 20% Sleep (2 lượt) → mục tiêu
- Tiền rơi: 53–205 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Nightreed Seed](../items/README.md) | 1 | 19/54 | 30% | 10.556% |
| [Nightreed](../items/README.md) | 15–25 | 19/54 | 30% | 10.556% |
| [Body Rune](../items/README.md) | 15–25 | 15/54 | 30% | 8.333% |
| [Culfish Shield](../items/README.md) | 1 | 1/54 | 30% | 0.556% |

### Gas Ball

- Combat lv **54**, HP **200**, tốc độ đánh 2.3s, damage type Normal, element Fire
- Max hit: Magic/Empowered: 259
- Armour 0, Ward 0, Power rating 1,546, Protection rating 145
- Skill levels: Hitpoints 20, Attack 1, Strength 1, Defence 53, Ranged 1, Magic 84
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,300, Stab Defence Bonus: 352, Slash Defence Bonus: 315, Crush Defence Bonus: 352, Block Defence Bonus: 389, Accurate Defence Bonus: 93, Powerful Defence Bonus: 130, Long-Range Defence Bonus: 100, Empowered Attack Bonus: 153, Empowered Defence Bonus: 348, Focused Defence Bonus: 394, Spell Max Hit: 182, Power rating (Normal Damage): 1,546, Protection rating (Normal Damage): 145
- Nơi xuất hiện: [Blackstone Basin](areas.md#blackstone-basin) (area), [Blackstone Gauntlet](dungeons.md#blackstone-gauntlet) (dungeon)
- Passives:
  - **Explosive**: gây Explosive lên đối thủ (On Death)
- Tiền rơi: 33–130 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blackstone Powder](../items/README.md) | 4–8 | 800/961 | 100% | 83.247% |
| [Adamantite Ore](../items/README.md) | 4–8 | 160/961 | 100% | 16.649% |
| [Burning Embers Gloves](../items/README.md) | 1 | 1/961 | 100% | 0.104% |

### Willow Treant

- Combat lv **54**, HP **480**, tốc độ đánh 3.1s, damage type Normal, element Earth
- Max hit: Magic/Focused: 185
- Armour 75, Ward 0, Power rating 1,546, Protection rating 214
- Skill levels: Hitpoints 48, Attack 1, Strength 1, Defence 53, Ranged 1, Magic 84
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 3,100, Stab Defence Bonus: 122, Slash Defence Bonus: 138, Crush Defence Bonus: 60, Block Defence Bonus: 138, Accurate Defence Bonus: 28, Powerful Defence Bonus: 13, Long-Range Defence Bonus: 44, Empowered Defence Bonus: 115, Focused Attack Bonus: 128, Focused Defence Bonus: 134, Armour: 75, Spell Max Hit: 130, Power rating (Normal Damage): 1,546, Protection rating (Normal Damage): 214
- Nơi xuất hiện: [Misty Thicket](areas.md#misty-thicket) (area)
- Special attacks:
  - [Crushing Branches](attacks.md#crushing-branches) (20% mỗi lượt): 2× 80% normal damage (cách 400ms); on-hit: 20% Stun → mục tiêu
- Passives:
  - **Treant**: 10% gây Stun lên đối thủ (khi đánh trúng)
- Tiền rơi: 70–270 Gold Pieces
- Guaranteed drops: 1× [Blessed Willow Log](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Willow Log](../items/README.md) | 25–50 | 720/1,661 | 50% | 21.674% |
| [Spikemoss Leaf](../items/README.md) | 50–75 | 432/1,661 | 50% | 13.004% |
| [Stick](../items/README.md) | 75–150 | 432/1,661 | 50% | 13.004% |
| [Treant Necklace](../items/README.md) | 1 | 72/1,661 | 50% | 2.167% |
| [Map to Ashen Lands](../items/README.md) | 1 | 4/1,661 | 50% | 0.12% |
| [Willow Tree Seed](../items/README.md) | 1 | 1/1,661 | 50% | 0.03% |

### Dire Wolf

- Combat lv **55**, HP **470**, tốc độ đánh 2.4s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 225
- Armour 0, Ward 0, Power rating 1,580, Protection rating 195
- Skill levels: Hitpoints 47, Attack 65, Strength 64, Defence 54, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Defence Bonus: 100, Slash Attack Bonus: 91, Slash Defence Bonus: 218, Crush Defence Bonus: 248, Block Defence Bonus: 230, Accurate Defence Bonus: 260, Powerful Defence Bonus: 159, Long-Range Defence Bonus: 307, Empowered Defence Bonus: 182, Focused Defence Bonus: 82, Melee Strength Bonus: 110, Lifesteal: 0.1, Power rating (Normal Damage): 1,580, Protection rating (Normal Damage): 195
- Nơi xuất hiện: [Towering Divide](areas.md#towering-divide) (area)
- Special attacks:
  - [Feral Bite](attacks.md#feral-bite) (20% mỗi lượt): 100% normal damage; on-hit: 50% Bleed → mục tiêu
- Passives:
  - **Bleed Strike**: 25% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: 69–265 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Raw Beef](../items/README.md) | 1–2 | 275/492 | 100% | 55.894% |
| [Wolf Fur](../items/README.md) | 20–40 | 120/492 | 100% | 24.39% |
| [Wolf Fang](../items/README.md) | 25–50 | 65/492 | 100% | 13.211% |
| [Adamant 2H Sword](../items/README.md) | 1 | 30/492 | 100% | 6.098% |
| [Dire Wolf Cloak](../items/README.md) | 1 | 2/492 | 100% | 0.407% |

### Green Dragon

- Combat lv **55**, HP **740**, tốc độ đánh 2.6s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 275
- Armour 0, Ward 0, Power rating 1,574, Protection rating 271
- Skill levels: Hitpoints 74, Attack 1, Strength 1, Defence 55, Ranged 85, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 119, Slash Defence Bonus: 134, Crush Defence Bonus: 134, Block Defence Bonus: 172, Accurate Defence Bonus: 248, Powerful Attack Bonus: 192, Powerful Defence Bonus: 286, Long-Range Defence Bonus: 210, Empowered Defence Bonus: 631, Focused Defence Bonus: 696, Ranged Strength Bonus: 106, Power rating (Normal Damage): 1,574, Protection rating (Normal Damage): 271
- Nơi xuất hiện: [Dragon's Pass](areas.md#dragon-s-pass) (area)
- Special attacks:
  - [Lesser Dragonbreath](attacks.md#lesser-dragonbreath) (20% mỗi lượt): 15× 15% normal damage (cách 150ms); on-hit: 40% Burn → mục tiêu
- Passives:
  - **Dragonscales**: +100% chance to ignore Burn
- Tiền rơi: 104–400 Gold Pieces
- Guaranteed drops: 1× [Small Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Green Dragonhide](../items/README.md) | 4–8 | 900/1,141 | 100% | 78.878% |
| [Small Green Dragonscale](../items/README.md) | 1–4 | 240/1,141 | 100% | 21.034% |
| [Dragonfang Stitch Kit](../items/README.md) | 1 | 1/1,141 | 100% | 0.088% |

### Soulsmith Novice

- Combat lv **55**, HP **1,350**, tốc độ đánh 2.8s, damage type Normal, element Water
- Max hit: Magic/Focused: 293
- Armour 0, Ward 0, Power rating 1,574, Protection rating 439
- Skill levels: Hitpoints 135, Attack 1, Strength 1, Defence 55, Ranged 1, Magic 85
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,800, Focused Attack Bonus: 130, Stab Defence Bonus: 250, Slash Defence Bonus: 279, Block Defence Bonus: 279, Crush Defence Bonus: 130, Accurate Defence Bonus: 71, Powerful Defence Bonus: 41, Long-Range Defence Bonus: 101, Empowered Defence Bonus: 238, Focused Defence Bonus: 275, Spell Max Hit: 205, Power rating (Normal Damage): 1,574, Protection rating (Normal Damage): 439
- Nơi xuất hiện: [Act 2 - Unfortunate Teller](areas.md#act-2-unfortunate-teller) (area), [Act 2 - Starlit Sky](areas.md#act-2-starlit-sky) (area)
- Special attacks:
  - [Soulrip](attacks.md#soulrip) (25% mỗi lượt): 100% normal damage + 10% HP hiện tại (Defender)
- Passives:
  - **Corrupting Touch**: 20% gây Blinded (1 lượt) lên đối thủ (khi đánh trúng); 20% gây Exposed (1 lượt) lên đối thủ (khi đánh trúng); 20% gây Slowed (1 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Soulsmith Whelp

- Combat lv **55**, HP **750**, tốc độ đánh 2.4s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 263
- Armour 0, Ward 0, Power rating 1,578, Protection rating 271
- Skill levels: Hitpoints 75, Attack 65, Strength 64, Defence 55, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,400, Slash Attack Bonus: 92, Melee Strength Bonus: 140, Stab Defence Bonus: 46, Slash Defence Bonus: 110, Block Defence Bonus: 116, Crush Defence Bonus: 126, Accurate Defence Bonus: 132, Powerful Defence Bonus: 78, Long-Range Defence Bonus: 158, Empowered Defence Bonus: 87, Focused Defence Bonus: 34, Power rating (Normal Damage): 1,578, Protection rating (Normal Damage): 271
- Nơi xuất hiện: [Act 2 - Unfortunate Teller](areas.md#act-2-unfortunate-teller) (area), [Act 2 - Starlit Sky](areas.md#act-2-starlit-sky) (area)
- Special attacks:
  - [Lunging Bite](attacks.md#lunging-bite) (25% mỗi lượt): 100% normal damage; pre-hit: Accurate (1 lượt) → bản thân; on-hit: 50% Bleed → mục tiêu
- Passives:
  - **Bleed Strike**: 25% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Murkwood Weaver

- Combat lv **56**, HP **510**, tốc độ đánh 2.8s, damage type Normal, element Air
- Max hit: Magic/Empowered: 184
- Armour 0, Ward 0, Power rating 1,615, Protection rating 222
- Skill levels: Hitpoints 51, Attack 1, Strength 1, Defence 55, Ranged 1, Magic 88
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 283, Slash Defence Bonus: 253, Crush Defence Bonus: 283, Block Defence Bonus: 313, Accurate Defence Bonus: 72, Powerful Defence Bonus: 102, Long-Range Defence Bonus: 78, Empowered Attack Bonus: 133, Empowered Defence Bonus: 279, Focused Defence Bonus: 316, Spell Max Hit: 128, Power rating (Normal Damage): 1,615, Protection rating (Normal Damage): 222
- Nơi xuất hiện: [Murkwoods](areas.md#murkwoods) (area), [Murkwood Lair](dungeons.md#murkwood-lair) (dungeon)
- Special attacks:
  - [Toxic Hypnosis](attacks.md#toxic-hypnosis) (20% mỗi lượt): 100% normal damage; on-hit: 15% Sleep (2 lượt) → mục tiêu, 30% Poison → mục tiêu
- Passives:
  - **Spider**: 30% gây Poison lên đối thủ (khi đánh trúng); 30% gây Ensnared (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 74–285 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Death Rune](../items/README.md) | 20–30 | 87/187 | 40% | 18.61% |
| [Spider Silk](../items/README.md) | 25–75 | 72/187 | 40% | 15.401% |
| [Amulet of Magic](../items/README.md) | 1–4 | 15/187 | 40% | 3.209% |
| [Toxic Weaver Hat](../items/README.md) | 1 | 12/187 | 40% | 2.567% |
| [Weaver Gloves](../items/README.md) | 1 | 1/187 | 40% | 0.214% |

### SeaGullwing

- Combat lv **56**, HP **480**, tốc độ đánh 2.5s, damage type Normal, element Neutral
- Max hit: Ranged/Long-Range: 279
- Armour 0, Ward 0, Power rating 1,608, Protection rating 226
- Skill levels: Hitpoints 48, Attack 1, Strength 1, Defence 56, Ranged 87, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,500, Long-Range Attack Bonus: 163, Ranged Strength Bonus: 105, Stab Defence Bonus: 141, Slash Defence Bonus: 115, Block Defence Bonus: 159, Crush Defence Bonus: 159, Accurate Defence Bonus: 292, Powerful Defence Bonus: 426, Long-Range Defence Bonus: 337, Empowered Defence Bonus: 818, Focused Defence Bonus: 742, Power rating (Normal Damage): 1,608, Protection rating (Normal Damage): 226
- Nơi xuất hiện: [Sea Cliffside](areas.md#sea-cliffside) (area)
- Special attacks:
  - [Gull Wing](attacks.md#gull-wing) (25% mỗi lượt): 2× 85% normal damage (cách 600ms)
- Passives:
  - **Wind Rider**: gây Wind Rider lên bản thân (khi tấn công)
- Tiền rơi: 80–340 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Feathers](../items/README.md) | 150–300 | 140/596 | 100% | 23.49% |
| [Maple Bow](../items/README.md) | 1 | 125/596 | 100% | 20.973% |
| [Adamant Arrows](../items/README.md) | 20–40 | 125/596 | 100% | 20.973% |
| [Rune Arrows](../items/README.md) | 20–40 | 90/596 | 100% | 15.101% |
| [Raw Cod](../items/README.md) | 3–6 | 80/596 | 100% | 13.423% |
| [Amulet of Ranged](../items/README.md) | 1 | 35/596 | 100% | 5.872% |
| [Gull Wing Bow](../items/README.md) | 1 | 1/596 | 100% | 0.168% |

### Blighted Torfish

- Combat lv **57**, HP **390**, tốc độ đánh 2.8s, damage type Normal, element Water
- Max hit: Melee/Block: 258
- Armour 0, Ward 12, Power rating 1,647, Protection rating 205
- Skill levels: Hitpoints 39, Attack 67, Strength 67, Defence 56, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 2,800, Block Attack Bonus: 102, Stab Defence Bonus: 291, Slash Defence Bonus: 167, Block Defence Bonus: 229, Crush Defence Bonus: 105, Accurate Defence Bonus: 260, Powerful Defence Bonus: 136, Long-Range Defence Bonus: 291, Empowered Defence Bonus: 86, Focused Defence Bonus: 191, Melee Strength Bonus: 129, Maximum Ward: 12, Power rating (Normal Damage): 1,647, Protection rating (Normal Damage): 205
- Nơi xuất hiện: [Crescent Lake](areas.md#crescent-lake) (area)
- Special attacks:
  - [Sharp Spin](attacks.md#sharp-spin) (25% mỗi lượt): 100% normal damage; pre-hit: Sharp Skin → bản thân
- Passives:
  - **Starblighted**: 10% gây Starblight (1 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Nightreed Seed](../items/README.md) | 1 | 30/83 | 30% | 10.843% |
| [Nightreed](../items/README.md) | 20–25 | 30/83 | 30% | 10.843% |
| [Silver Ruby Amulet](../items/README.md) | 1 | 15/83 | 30% | 5.422% |
| [Silver Emerald Ring](../items/README.md) | 1 | 7/83 | 30% | 2.53% |
| [Torfish Platebody](../items/README.md) | 1 | 1/83 | 30% | 0.361% |

### Baby Black Dragon

- Combat lv **58**, HP **570**, tốc độ đánh 2.8s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 279
- Armour 0, Ward 0, Power rating 1,677, Protection rating 269
- Skill levels: Hitpoints 57, Attack 1, Strength 1, Defence 60, Ranged 90, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 97, Slash Defence Bonus: 109, Crush Defence Bonus: 109, Block Defence Bonus: 141, Accurate Defence Bonus: 205, Powerful Attack Bonus: 170, Powerful Defence Bonus: 237, Long-Range Defence Bonus: 173, Empowered Defence Bonus: 524, Focused Defence Bonus: 578, Ranged Strength Bonus: 100, Power rating (Normal Damage): 1,677, Protection rating (Normal Damage): 269
- Nơi xuất hiện: [Black Dragon's Lair](dungeons.md#black-dragon-s-lair) (dungeon)
- Passives:
  - **Black Dragon**: +100% chance to ignore Burn; 25% gây Scorch lên đối thủ (khi bị đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Blackstone Roller

- Combat lv **58**, HP **520**, tốc độ đánh 2.5s, damage type Normal, element Neutral
- Max hit: Melee/Block: 278
- Armour 80, Ward 0, Power rating 1,665, Protection rating 230
- Skill levels: Hitpoints 52, Attack 68, Strength 68, Defence 57, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 2,500, Stab Defence Bonus: 192, Slash Defence Bonus: 108, Crush Defence Bonus: 66, Block Attack Bonus: 123, Block Defence Bonus: 150, Accurate Defence Bonus: 171, Powerful Defence Bonus: 87, Long-Range Defence Bonus: 192, Empowered Defence Bonus: 52, Focused Defence Bonus: 122, Melee Strength Bonus: 142, Armour: 80, Power rating (Normal Damage): 1,665, Protection rating (Normal Damage): 230
- Nơi xuất hiện: [Blackstone Basin](areas.md#blackstone-basin) (area)
- Special attacks:
  - [Steam Roller](attacks.md#steam-roller) (20% mỗi lượt): 100% normal damage; pre-hit: Haste (2 lượt) → bản thân
- Passives:
  - **Burning Body**: 30% gây Burn lên đối thủ (khi đánh trúng); 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 75–290 Gold Pieces
- Guaranteed drops: 1× [Blessed Core](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blackstone](../items/README.md) | 2–5 | 45/121 | 100% | 37.19% |
| [Runite Ore](../items/README.md) | 6–8 | 30/121 | 100% | 24.793% |
| [Blackstone Powder](../items/README.md) | 30–60 | 30/121 | 100% | 24.793% |
| [Uncut Ruby](../items/README.md) | 5–15 | 15/121 | 100% | 12.397% |
| [Rune Boots](../items/README.md) | 1 | 1/121 | 100% | 0.826% |

### Silt Mass

- Combat lv **58**, HP **800**, tốc độ đánh 3s, damage type Normal, element Water
- Max hit: Magic/Focused: 305
- Armour 0, Ward 0, Power rating 1,663, Protection rating 310
- Skill levels: Hitpoints 80, Attack 1, Strength 1, Defence 58, Ranged 1, Magic 90
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 3,000, Focused Attack Bonus: 137, Stab Defence Bonus: 264, Slash Defence Bonus: 295, Block Defence Bonus: 295, Crush Defence Bonus: 138, Accurate Defence Bonus: 76, Powerful Defence Bonus: 44, Long-Range Defence Bonus: 107, Empowered Defence Bonus: 252, Focused Defence Bonus: 290, Spell Max Hit: 210, Power rating (Normal Damage): 1,663, Protection rating (Normal Damage): 310
- Nơi xuất hiện: [Silted Oasis](areas.md#silted-oasis) (area)
- Special attacks:
  - [Silt Manipulation](attacks.md#silt-manipulation) (25% mỗi lượt): 2× 75% normal damage (cách 400ms); on-hit: 50% Silt Burns → mục tiêu
  - [Silt Plunge](attacks.md#silt-plunge) (10% mỗi lượt): 100% normal damage; on-hit: Silt Burns → mục tiêu
- Passives:
  - **Silt Burns**: 30% gây Silt Burns lên đối thủ (khi tấn công)
- Tiền rơi: 124–544 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Pile of Silt](../items/README.md) | 150–200 | 200/646 | 100% | 30.96% |
| [Water Rune](../items/README.md) | 25–50 | 120/646 | 100% | 18.576% |
| [Earth Rune](../items/README.md) | 25–50 | 110/646 | 100% | 17.028% |
| [Death Rune](../items/README.md) | 25–50 | 90/646 | 100% | 13.932% |
| [Mud Wizard Hat](../items/README.md) | 1–2 | 60/646 | 100% | 9.288% |
| [Mud Wizard Bottoms](../items/README.md) | 1–2 | 40/646 | 100% | 6.192% |
| [Mud Wizard Robe](../items/README.md) | 1–2 | 25/646 | 100% | 3.87% |
| [Silt Mass Robe](../items/README.md) | 1 | 1/646 | 100% | 0.155% |

### Ice Yeti

- Combat lv **60**, HP **4,200**, tốc độ đánh 2.8s, damage type Normal, element Neutral
- Max hit: Ranged/Powerful: 339
- Armour 0, Ward 0, Power rating 1,732, Protection rating 741
- Skill levels: Hitpoints 420, Attack 1, Strength 1, Defence 60, Ranged 94, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,800, Powerful Attack Bonus: 287, Ranged Strength Bonus: 129, Stab Defence Bonus: 226, Slash Defence Bonus: 231, Block Defence Bonus: 98, Crush Defence Bonus: 122, Accurate Defence Bonus: 268, Powerful Defence Bonus: 280, Long-Range Defence Bonus: 255, Empowered Defence Bonus: 288, Focused Defence Bonus: 292, Power rating (Normal Damage): 1,732, Protection rating (Normal Damage): 741
- Nơi xuất hiện: [Act 2 - Cold Plunge](areas.md#act-2-cold-plunge) (area)
- Special attacks:
  - [Ice Chunk Barrage](attacks.md#ice-chunk-barrage) (35% mỗi lượt): 4× 75% normal damage (cách 450ms); on-hit: 30% Slowed (2 lượt) → mục tiêu
- Passives:
  - **Overwhelming Strength**: +30% of max hit as min hit
- Tiền rơi: –
- Guaranteed drops: 1× [Icy Strand](../items/README.md)
- Drop table: _(không có)_

### Sand Scorpion

- Combat lv **60**, HP **610**, tốc độ đánh 2.9s, damage type Normal, element Earth
- Max hit: Melee/Crush: 221
- Armour 0, Ward 0, Power rating 1,715, Protection rating 264
- Skill levels: Hitpoints 61, Attack 70, Strength 70, Defence 59, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 2,900, Stab Defence Bonus: 351, Slash Defence Bonus: 146, Crush Attack Bonus: 118, Crush Defence Bonus: 310, Block Defence Bonus: 433, Accurate Defence Bonus: 146, Powerful Defence Bonus: 310, Long-Range Defence Bonus: 228, Empowered Defence Bonus: 122, Focused Defence Bonus: 262, Melee Strength Bonus: 95, Power rating (Normal Damage): 1,715, Protection rating (Normal Damage): 264
- Nơi xuất hiện: [Desert Plains](areas.md#desert-plains) (area)
- Special attacks:
  - [Scorpion Sting](attacks.md#scorpion-sting) (20% mỗi lượt): 125% normal damage; on-hit: 50% Sting → mục tiêu, 50% Poison → mục tiêu
- Passives:
  - **Sand Covered**: gây Blind (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 87–335 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Poisonous Gland](../items/README.md) | 20–40 | 120/137 | 50% | 43.796% |
| [Adamant Mallet](../items/README.md) | 1 | 8/137 | 50% | 2.92% |
| [Rune Mallet](../items/README.md) | 1 | 6/137 | 50% | 2.19% |
| [Dawnsteel Mallet](../items/README.md) | 1 | 2/137 | 50% | 0.73% |
| [Scorpion Tail](../items/README.md) | 1 | 1/137 | 50% | 0.365% |

### Stone Elemental

- Combat lv **60**, HP **550**, tốc độ đánh 2.8s, damage type Normal, element Earth
- Max hit: Ranged/Powerful: 225
- Armour 70, Ward 0, Power rating 1,725, Protection rating 238
- Skill levels: Hitpoints 55, Attack 1, Strength 1, Defence 59, Ranged 94, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 43, Slash Defence Bonus: 50, Crush Defence Bonus: 50, Block Defence Bonus: 67, Accurate Defence Bonus: 102, Powerful Attack Bonus: 173, Powerful Defence Bonus: 119, Long-Range Defence Bonus: 85, Empowered Defence Bonus: 266, Focused Defence Bonus: 294, Ranged Strength Bonus: 63, Armour: 70, Power rating (Normal Damage): 1,725, Protection rating (Normal Damage): 238
- Nơi xuất hiện: [Towering Divide](areas.md#towering-divide) (area)
- Special attacks:
  - [Rock Barrage](attacks.md#rock-barrage) (20% mỗi lượt): 4× 45% normal damage (cách 400ms); on-hit: 25% Stun → mục tiêu
- Tiền rơi: 79–305 Gold Pieces
- Guaranteed drops: 1× [Blessed Core](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Stone](../items/README.md) | 25–50 | 30/76 | 75% | 29.605% |
| [Adamant Javelin](../items/README.md) | 10–30 | 15/76 | 75% | 14.803% |
| [Adamant 2H Throw Hammer](../items/README.md) | 10–30 | 12/76 | 75% | 11.842% |
| [Rune Javelin](../items/README.md) | 10–30 | 10/76 | 75% | 9.868% |
| [Rune 2H Throw Hammer](../items/README.md) | 10–30 | 8/76 | 75% | 7.895% |
| [Rock Barrage Gloves](../items/README.md) | 1 | 1/76 | 75% | 0.987% |

### Stone Gargoyle

- Combat lv **60**, HP **500**, tốc độ đánh 2.6s, damage type Normal, element Earth
- Max hit: Melee/Slash: 250
- Armour 60, Ward 0, Power rating 1,722, Protection rating 242
- Skill levels: Hitpoints 50, Attack 72, Strength 68, Defence 60, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 51, Slash Attack Bonus: 98, Slash Defence Bonus: 120, Crush Defence Bonus: 137, Block Defence Bonus: 127, Accurate Defence Bonus: 144, Powerful Defence Bonus: 85, Long-Range Defence Bonus: 172, Empowered Defence Bonus: 96, Focused Defence Bonus: 39, Melee Strength Bonus: 121, Armour: 60, Power rating (Normal Damage): 1,722, Protection rating (Normal Damage): 242
- Nơi xuất hiện: [Mausoleum](areas.md#mausoleum) (area)
- Special attacks:
  - [Lacerating Swipes](attacks.md#lacerating-swipes) (20% mỗi lượt): 3× 60% normal damage (cách 300ms); on-hit: 30% Bleed → mục tiêu
- Passives:
  - **Petrify**: 15% gây Stun lên đối thủ (đầu trận)
- Tiền rơi: 102–393 Gold Pieces
- Guaranteed drops: 1× [Blessed Core](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Stone](../items/README.md) | 15–30 | 240/514 | 100% | 46.693% |
| [Runite Ore](../items/README.md) | 10–20 | 120/514 | 100% | 23.346% |
| [Silver Bar](../items/README.md) | 10–20 | 90/514 | 100% | 17.51% |
| [Gold Bar](../items/README.md) | 10–20 | 60/514 | 100% | 11.673% |
| [Petrifying Amulet](../items/README.md) | 1 | 3/514 | 100% | 0.584% |
| [Graverobbers Satchel](../items/README.md) | 1 | 1/514 | 100% | 0.195% |

### Spiky Slug

- Combat lv **61**, HP **630**, tốc độ đánh 2.7s, damage type Normal, element Fire
- Max hit: Magic/Focused: 301
- Armour 50, Ward 0, Power rating 1,759, Protection rating 269
- Skill levels: Hitpoints 63, Attack 1, Strength 1, Defence 60, Ranged 1, Magic 96
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Defence Bonus: 180, Slash Defence Bonus: 202, Crush Defence Bonus: 92, Block Defence Bonus: 202, Accurate Defence Bonus: 48, Powerful Defence Bonus: 26, Long-Range Defence Bonus: 70, Empowered Defence Bonus: 170, Focused Attack Bonus: 172, Focused Defence Bonus: 197, Armour: 50, Spell Max Hit: 203, Power rating (Normal Damage): 1,759, Protection rating (Normal Damage): 269
- Nơi xuất hiện: [Blackstone Basin](areas.md#blackstone-basin) (area)
- Special attacks:
  - [Burning Trails](attacks.md#burning-trails) (20% mỗi lượt): 100% normal damage (cách 1ms); on-hit: 50% Burn → mục tiêu
- Passives:
  - **Burning Body**: 30% gây Burn lên đối thủ (khi đánh trúng); 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 89–345 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blackstone](../items/README.md) | 3–5 | 85/248 | 100% | 34.274% |
| [Blackstone Powder](../items/README.md) | 30–50 | 77/248 | 100% | 31.048% |
| [Ash](../items/README.md) | 8–16 | 50/248 | 100% | 20.161% |
| [Charcoal](../items/README.md) | 8–16 | 35/248 | 100% | 14.113% |
| [Burning Avoidance Ring](../items/README.md) | 1 | 1/248 | 100% | 0.403% |

### Phantasm Knight

- Combat lv **62**, HP **610**, tốc độ đánh 2.7s, damage type Normal, element Water
- Max hit: Melee/Block: 309
- Armour 0, Ward 12, Power rating 1,766, Protection rating 273
- Skill levels: Hitpoints 61, Attack 76, Strength 68, Defence 61, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Defence Bonus: 312, Slash Defence Bonus: 180, Crush Defence Bonus: 114, Block Attack Bonus: 106, Block Defence Bonus: 246, Accurate Defence Bonus: 279, Powerful Defence Bonus: 147, Long-Range Defence Bonus: 312, Empowered Defence Bonus: 94, Focused Defence Bonus: 206, Melee Strength Bonus: 165, Maximum Ward: 12, Power rating (Normal Damage): 1,766, Protection rating (Normal Damage): 273
- Nơi xuất hiện: [Mausoleum](areas.md#mausoleum) (area)
- Special attacks:
  - [Phantasm Strike](attacks.md#phantasm-strike) (20% mỗi lượt): 2× 100% normal damage (cách 300ms); pre-hit: Phantasm (2 lượt) → bản thân
- Passives:
  - **Spirit**: 30% gây Evasive lên bản thân (khi bị đánh trúng)
- Tiền rơi: 107–412 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Rune Sword](../items/README.md) | 1 | 30/121 | 60% | 14.876% |
| [Rune Defender](../items/README.md) | 1 | 25/121 | 60% | 12.397% |
| [Attuned Essence](../items/README.md) | 25–100 | 25/121 | 60% | 12.397% |
| [Gold Ruby Ring](../items/README.md) | 1 | 20/121 | 60% | 9.917% |
| [Gold Ruby Amulet](../items/README.md) | 1 | 15/121 | 60% | 7.438% |
| [Rune Platelegs](../items/README.md) | 1 | 5/121 | 60% | 2.479% |
| [Phantasm Sword](../items/README.md) | 1 | 1/121 | 60% | 0.496% |

### Phantasm Orb

- Combat lv **62**, HP **610**, tốc độ đánh 2.7s, damage type Normal, element Water
- Max hit: Magic/Empowered: 308
- Armour 0, Ward 12, Power rating 1,766, Protection rating 273
- Skill levels: Hitpoints 61, Attack 1, Strength 1, Defence 61, Ranged 1, Magic 96
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Defence Bonus: 312, Slash Defence Bonus: 279, Crush Defence Bonus: 312, Block Defence Bonus: 345, Accurate Defence Bonus: 81, Powerful Defence Bonus: 114, Long-Range Defence Bonus: 87, Empowered Attack Bonus: 145, Empowered Defence Bonus: 307, Focused Defence Bonus: 348, Maximum Ward: 12, Spell Max Hit: 208, Power rating (Normal Damage): 1,766, Protection rating (Normal Damage): 273
- Nơi xuất hiện: [Mausoleum](areas.md#mausoleum) (area)
- Special attacks:
  - [Phantasm Strike](attacks.md#phantasm-strike) (20% mỗi lượt): 2× 100% normal damage (cách 300ms); pre-hit: Phantasm (2 lượt) → bản thân
- Passives:
  - **Spirit**: 30% gây Evasive lên bản thân (khi bị đánh trúng)
- Tiền rơi: 107–412 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Death Rune](../items/README.md) | 25–30 | 50/141 | 100% | 35.461% |
| [Attuned Essence](../items/README.md) | 25–100 | 25/141 | 100% | 17.73% |
| [Gold Sapphire Ring](../items/README.md) | 1 | 25/141 | 100% | 17.73% |
| [Gold Sapphire Amulet](../items/README.md) | 1 | 20/141 | 100% | 14.184% |
| [Mystic Fire Wand](../items/README.md) | 1 | 15/141 | 100% | 10.638% |
| [Decay Rune](../items/README.md) | 25–50 | 5/141 | 100% | 3.546% |
| [Phantasm Wand](../items/README.md) | 1 | 1/141 | 100% | 0.709% |

### Phantasm Wraith

- Combat lv **62**, HP **610**, tốc độ đánh 3.1s, damage type Normal, element Water
- Max hit: Ranged/Accurate: 308
- Armour 0, Ward 12, Power rating 1,766, Protection rating 273
- Skill levels: Hitpoints 61, Attack 1, Strength 1, Defence 61, Ranged 96, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 3,100, Stab Defence Bonus: 147, Slash Defence Bonus: 81, Crush Defence Bonus: 147, Block Defence Bonus: 114, Accurate Attack Bonus: 177, Accurate Defence Bonus: 246, Powerful Defence Bonus: 180, Long-Range Defence Bonus: 312, Empowered Defence Bonus: 598, Focused Defence Bonus: 542, Ranged Strength Bonus: 108, Maximum Ward: 12, Power rating (Normal Damage): 1,766, Protection rating (Normal Damage): 273
- Nơi xuất hiện: [Mausoleum](areas.md#mausoleum) (area)
- Special attacks:
  - [Phantasm Strike](attacks.md#phantasm-strike) (20% mỗi lượt): 2× 100% normal damage (cách 300ms); pre-hit: Phantasm (2 lượt) → bản thân
- Passives:
  - **Spirit**: 30% gây Evasive lên bản thân (khi bị đánh trúng)
- Tiền rơi: 107–412 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Rune Arrows](../items/README.md) | 5–15 | 30/121 | 100% | 24.793% |
| [Emerald Bolts](../items/README.md) | 5–15 | 25/121 | 100% | 20.661% |
| [Attuned Essence](../items/README.md) | 25–100 | 25/121 | 100% | 20.661% |
| [Gold Emerald Ring](../items/README.md) | 1 | 20/121 | 100% | 16.529% |
| [Gold Emerald Amulet](../items/README.md) | 1 | 15/121 | 100% | 12.397% |
| [Diamond Bolts](../items/README.md) | 5–15 | 5/121 | 100% | 4.132% |
| [Phantasm Crossbow](../items/README.md) | 1 | 1/121 | 100% | 0.826% |

### Sea Pegasus

- Combat lv **62**, HP **600**, tốc độ đánh 3s, damage type Normal, element Air
- Max hit: Magic/Empowered: 314
- Armour 0, Ward 0, Power rating 1,787, Protection rating 277
- Skill levels: Hitpoints 60, Attack 1, Strength 1, Defence 62, Ranged 1, Magic 97
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 3,000, Empowered Attack Bonus: 146, Stab Defence Bonus: 316, Slash Defence Bonus: 283, Block Defence Bonus: 349, Crush Defence Bonus: 316, Accurate Defence Bonus: 82, Powerful Defence Bonus: 115, Long-Range Defence Bonus: 89, Empowered Defence Bonus: 311, Focused Defence Bonus: 353, Spell Max Hit: 211, Power rating (Normal Damage): 1,787, Protection rating (Normal Damage): 277
- Nơi xuất hiện: [Sea Cliffside](areas.md#sea-cliffside) (area)
- Special attacks:
  - [Slicing Winds](attacks.md#slicing-winds) (25% mỗi lượt): 3× 60% normal damage (cách 300ms); on-hit: Exposed (2 lượt) → mục tiêu, 30% Bleed → mục tiêu
- Passives:
  - **Wind Rider**: gây Wind Rider lên bản thân (khi tấn công)
- Tiền rơi: 80–340 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Air Rune](../items/README.md) | 50–100 | 50/104 | 100% | 48.077% |
| [Decay Rune](../items/README.md) | 20–40 | 30/104 | 100% | 28.846% |
| [Amulet of Magic](../items/README.md) | 1 | 11/104 | 100% | 10.577% |
| [Raw Sea Bass](../items/README.md) | 5–10 | 8/104 | 100% | 7.692% |
| [Air Fury Staff](../items/README.md) | 1–3 | 3/104 | 100% | 2.885% |
| [Smoke Wizard Robe](../items/README.md) | 1–3 | 1/104 | 100% | 0.962% |
| [Gold Sapphire Amulet](../items/README.md) | 1 | 1/104 | 100% | 0.962% |

### Zuraxa, the Brood Mother

- Combat lv **62**, HP **1,100**, tốc độ đánh 2.7s, damage type Normal, element Air
- Max hit: Melee/Stab: 251
- Armour 0, Ward 0, Power rating 1,774, Protection rating 704
- Skill levels: Hitpoints 110, Attack 78, Strength 70, Defence 57, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Attack Bonus: 156, Stab Defence Bonus: 358, Slash Defence Bonus: 395, Crush Defence Bonus: 217, Block Defence Bonus: 170, Accurate Defence Bonus: 264, Powerful Defence Bonus: 452, Long-Range Defence Bonus: 405, Empowered Defence Bonus: 304, Focused Defence Bonus: 143, Melee Strength Bonus: 117, Power rating (Normal Damage): 1,774, Protection rating (Normal Damage): 704
- Nơi xuất hiện: [Murkwood Lair](dungeons.md#murkwood-lair) (dungeon)
- Special attacks:
  - [Toxic Hypnosis](attacks.md#toxic-hypnosis) (20% mỗi lượt): 100% normal damage; on-hit: 15% Sleep (2 lượt) → mục tiêu, 30% Poison → mục tiêu
  - [Vicious Stabs](attacks.md#vicious-stabs) (20% mỗi lượt): 2× 70% normal damage (cách 500ms); on-hit: 30% Sting → mục tiêu, 30% Poison → mục tiêu
- Passives:
  - **Spider**: 30% gây Poison lên đối thủ (khi đánh trúng); 30% gây Ensnared (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Sand Nomad

- Combat lv **63**, HP **680**, tốc độ đánh 2.4s, damage type Normal, element Air
- Max hit: Melee/Stab: 313
- Armour 0, Ward 0, Power rating 1,809, Protection rating 304
- Skill levels: Hitpoints 68, Attack 77, Strength 71, Defence 62, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Attack Bonus: 130, Stab Defence Bonus: 326, Slash Defence Bonus: 361, Crush Defence Bonus: 197, Block Defence Bonus: 154, Accurate Defence Bonus: 240, Powerful Defence Bonus: 412, Long-Range Defence Bonus: 369, Empowered Defence Bonus: 276, Focused Defence Bonus: 129, Melee Strength Bonus: 160, Power rating (Normal Damage): 1,809, Protection rating (Normal Damage): 304
- Nơi xuất hiện: [Desert Plains](areas.md#desert-plains) (area)
- Special attacks:
  - [Sand Ambush](attacks.md#sand-ambush) (20% mỗi lượt): 0% normal damage; pre-hit: Vanished (2 lượt) → bản thân, Ambush → mục tiêu
- Passives:
  - **Sand Covered**: gây Blind (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 96–370 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Adamant Dagger](../items/README.md) | 1–3 | 80/183 | 25% | 10.929% |
| [Rune Dagger](../items/README.md) | 1–3 | 60/183 | 25% | 8.197% |
| [Dawnsteel Dagger](../items/README.md) | 1–3 | 40/183 | 25% | 5.464% |
| [Sand Nomad Cape](../items/README.md) | 1 | 2/183 | 25% | 0.273% |
| [Nomad Cooking Pot](../items/README.md) | 1 | 1/183 | 25% | 0.137% |

### Phantasm Guardian

- Combat lv **64**, HP **640**, tốc độ đánh 2.7s, damage type Normal, element Water
- Max hit: Magic/Focused: 316
- Armour 0, Ward 13, Power rating 1,834, Protection rating 282
- Skill levels: Hitpoints 64, Attack 1, Strength 1, Defence 63, Ranged 1, Magic 100
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Defence Bonus: 289, Slash Defence Bonus: 323, Crush Defence Bonus: 152, Block Defence Bonus: 323, Accurate Defence Bonus: 84, Powerful Defence Bonus: 50, Long-Range Defence Bonus: 118, Empowered Defence Bonus: 276, Focused Attack Bonus: 150, Focused Defence Bonus: 318, Maximum Ward: 13, Spell Max Hit: 210, Power rating (Normal Damage): 1,834, Protection rating (Normal Damage): 282
- Nơi xuất hiện: [Mausoleum](areas.md#mausoleum) (area)
- Special attacks:
  - [Phantasm Strike](attacks.md#phantasm-strike) (20% mỗi lượt): 2× 100% normal damage (cách 300ms); pre-hit: Phantasm (2 lượt) → bản thân
  - [Phantasm Guard](attacks.md#phantasm-guard) (20% mỗi lượt): 0% normal damage; pre-hit: Guarded (3 lượt) → bản thân
- Passives:
  - **Spirit**: 30% gây Evasive lên bản thân (khi bị đánh trúng)
- Tiền rơi: 111–430 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Rune Boots](../items/README.md) | 1 | 30/121 | 100% | 24.793% |
| [Rune Helmet](../items/README.md) | 1 | 25/121 | 100% | 20.661% |
| [Attuned Essence](../items/README.md) | 30–120 | 25/121 | 100% | 20.661% |
| [Gold Diamond Ring](../items/README.md) | 1 | 20/121 | 100% | 16.529% |
| [Gold Diamond Amulet](../items/README.md) | 1 | 15/121 | 100% | 12.397% |
| [Rune Platebody](../items/README.md) | 1 | 5/121 | 100% | 4.132% |
| [Phantasm Shield](../items/README.md) | 1 | 1/121 | 100% | 0.826% |

### Savage Dire Wolf

- Combat lv **64**, HP **600**, tốc độ đánh 2.4s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 283
- Armour 0, Ward 0, Power rating 1,834, Protection rating 282
- Skill levels: Hitpoints 60, Attack 75, Strength 75, Defence 63, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Defence Bonus: 118, Slash Attack Bonus: 105, Slash Defence Bonus: 255, Crush Defence Bonus: 289, Block Defence Bonus: 268, Accurate Defence Bonus: 302, Powerful Defence Bonus: 186, Long-Range Defence Bonus: 357, Empowered Defence Bonus: 214, Focused Defence Bonus: 98, Melee Strength Bonus: 130, Lifesteal: 0.1, Power rating (Normal Damage): 1,834, Protection rating (Normal Damage): 282
- Nơi xuất hiện: [Towering Divide](areas.md#towering-divide) (area)
- Special attacks:
  - [Lacerating Swipes](attacks.md#lacerating-swipes) (20% mỗi lượt): 3× 60% normal damage (cách 300ms); on-hit: 30% Bleed → mục tiêu
- Passives:
  - **Bleed Strike**: 25% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: 85–330 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Raw Beef](../items/README.md) | 1–3 | 200/326 | 100% | 61.35% |
| [Wolf Fur](../items/README.md) | 25–50 | 70/326 | 100% | 21.472% |
| [Wolf Fang](../items/README.md) | 30–60 | 40/326 | 100% | 12.27% |
| [Rune Scimitar](../items/README.md) | 1 | 15/326 | 100% | 4.601% |
| [Lacerating Swipes Claws](../items/README.md) | 1 | 1/326 | 100% | 0.307% |

### Blue Dragon

- Combat lv **65**, HP **850**, tốc độ đánh 2.6s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 330
- Armour 0, Ward 0, Power rating 1,848, Protection rating 347
- Skill levels: Hitpoints 85, Attack 1, Strength 1, Defence 65, Ranged 100, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 142, Slash Defence Bonus: 160, Crush Defence Bonus: 160, Block Defence Bonus: 204, Accurate Defence Bonus: 293, Powerful Attack Bonus: 222, Powerful Defence Bonus: 338, Long-Range Defence Bonus: 249, Empowered Defence Bonus: 743, Focused Defence Bonus: 820, Ranged Strength Bonus: 114, Power rating (Normal Damage): 1,848, Protection rating (Normal Damage): 347
- Nơi xuất hiện: [Dragon's Pass](areas.md#dragon-s-pass) (area)
- Special attacks:
  - [Lesser Dragonbreath](attacks.md#lesser-dragonbreath) (20% mỗi lượt): 15× 15% normal damage (cách 150ms); on-hit: 40% Burn → mục tiêu
- Passives:
  - **Dragonscales**: +100% chance to ignore Burn
- Tiền rơi: 118–455 Gold Pieces
- Guaranteed drops: 1× [Small Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blue Dragonhide](../items/README.md) | 4–8 | 24/25 | 100% | 96% |
| [Small Blue Dragonscale](../items/README.md) | 4–8 | 1/25 | 100% | 4% |

### Sand Spitter

- Combat lv **65**, HP **700**, tốc độ đánh 2.6s, damage type Normal, element Earth
- Max hit: Ranged/Accurate: 341
- Armour 0, Ward 0, Power rating 1,848, Protection rating 319
- Skill levels: Hitpoints 70, Attack 1, Strength 1, Defence 65, Ranged 100, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 204, Slash Defence Bonus: 115, Crush Defence Bonus: 204, Block Defence Bonus: 160, Accurate Attack Bonus: 222, Accurate Defence Bonus: 338, Powerful Defence Bonus: 249, Long-Range Defence Bonus: 427, Empowered Defence Bonus: 820, Focused Defence Bonus: 743, Ranged Strength Bonus: 120, Power rating (Normal Damage): 1,848, Protection rating (Normal Damage): 319
- Nơi xuất hiện: [Sea of Sand](areas.md#sea-of-sand) (area)
- Special attacks:
  - [Sand Toss](attacks.md#sand-toss) (25% mỗi lượt): 100% normal damage; on-hit: Blinded (2 lượt) → mục tiêu
- Tiền rơi: 98–380 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Bucket of Sand](../items/README.md) | 5–10 | 80/211 | 50% | 18.957% |
| [Rune Arrowtips](../items/README.md) | 5–10 | 80/211 | 50% | 18.957% |
| [Sandstone](../items/README.md) | 5–10 | 50/211 | 50% | 11.848% |
| [Sand Toss Gloves](../items/README.md) | 1 | 1/211 | 50% | 0.237% |

### Blackstone Shooter

- Combat lv **66**, HP **690**, tốc độ đánh 2.6s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 321
- Armour 90, Ward 0, Power rating 1,889, Protection rating 319
- Skill levels: Hitpoints 69, Attack 1, Strength 1, Defence 65, Ranged 103, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 67, Slash Defence Bonus: 76, Crush Defence Bonus: 76, Block Defence Bonus: 100, Accurate Defence Bonus: 147, Powerful Attack Bonus: 225, Powerful Defence Bonus: 170, Long-Range Defence Bonus: 123, Empowered Defence Bonus: 378, Focused Defence Bonus: 417, Ranged Strength Bonus: 105, Armour: 90, Power rating (Normal Damage): 1,889, Protection rating (Normal Damage): 319
- Nơi xuất hiện: [Blackstone Basin](areas.md#blackstone-basin) (area)
- Special attacks:
  - [Steam Shooter](attacks.md#steam-shooter) (20% mỗi lượt): 4× 45% normal damage (cách 300ms)
- Passives:
  - **Burning Body**: 30% gây Burn lên đối thủ (khi đánh trúng); 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 97–375 Gold Pieces
- Guaranteed drops: 1× [Blessed Core](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blackstone Powder](../items/README.md) | 35–70 | 65/201 | 100% | 32.338% |
| [Blackstone](../items/README.md) | 5–8 | 60/201 | 100% | 29.851% |
| [Ruby Bolts](../items/README.md) | 5–15 | 40/201 | 100% | 19.9% |
| [Blackstone Bolts](../items/README.md) | 5–15 | 35/201 | 100% | 17.413% |
| [Steam Shooter Crossbow](../items/README.md) | 1 | 1/201 | 100% | 0.498% |

### Sand Nomad Trapper

- Combat lv **66**, HP **740**, tốc độ đánh 2.6s, damage type Normal, element Earth
- Max hit: Ranged/Accurate: 321
- Armour 0, Ward 0, Power rating 1,889, Protection rating 319
- Skill levels: Hitpoints 74, Attack 1, Strength 1, Defence 65, Ranged 103, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 206, Slash Defence Bonus: 116, Crush Defence Bonus: 206, Block Defence Bonus: 161, Accurate Attack Bonus: 225, Accurate Defence Bonus: 341, Powerful Defence Bonus: 251, Long-Range Defence Bonus: 431, Empowered Defence Bonus: 829, Focused Defence Bonus: 752, Ranged Strength Bonus: 105, Power rating (Normal Damage): 1,889, Protection rating (Normal Damage): 319
- Nơi xuất hiện: [Desert Plains](areas.md#desert-plains) (area)
- Special attacks:
  - [Sand Trap](attacks.md#sand-trap) (20% mỗi lượt): 100% normal damage; on-hit: Ensnared (2 lượt) → mục tiêu
- Passives:
  - **Sand Covered**: gây Blind (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 104–400 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Adamant Crossbow](../items/README.md) | 1–2 | 20/56 | 20% | 7.143% |
| [Rune Crossbow](../items/README.md) | 1–2 | 15/56 | 20% | 5.357% |
| [Emerald Bolts](../items/README.md) | 25–50 | 12/56 | 20% | 4.286% |
| [Dawnsteel Crossbow](../items/README.md) | 1–2 | 8/56 | 20% | 2.857% |
| [Sand Trap Net](../items/README.md) | 1 | 1/56 | 20% | 0.357% |

### Young Black Dragon

- Combat lv **66**, HP **730**, tốc độ đánh 2.8s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 368
- Armour 0, Ward 0, Power rating 1,876, Protection rating 338
- Skill levels: Hitpoints 73, Attack 1, Strength 1, Defence 69, Ranged 100, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 111, Slash Defence Bonus: 126, Crush Defence Bonus: 126, Block Defence Bonus: 162, Accurate Defence Bonus: 234, Powerful Attack Bonus: 189, Powerful Defence Bonus: 270, Long-Range Defence Bonus: 198, Empowered Defence Bonus: 595, Focused Defence Bonus: 656, Ranged Strength Bonus: 135, Power rating (Normal Damage): 1,876, Protection rating (Normal Damage): 338
- Nơi xuất hiện: [Black Dragon's Lair](dungeons.md#black-dragon-s-lair) (dungeon)
- Special attacks:
  - [Lesser Dragonbreath](attacks.md#lesser-dragonbreath) (20% mỗi lượt): 15× 15% normal damage (cách 150ms); on-hit: 40% Burn → mục tiêu
- Passives:
  - **Black Dragon**: +100% chance to ignore Burn; 25% gây Scorch lên đối thủ (khi bị đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Magic Amalgamation

- Combat lv **67**, HP **1,100**, tốc độ đánh 3s, damage type Normal, element Earth
- Max hit: Magic/Empowered: 295
- Armour 0, Ward 0, Power rating 1,931, Protection rating 446
- Skill levels: Hitpoints 110, Attack 1, Strength 1, Defence 67, Ranged 1, Magic 105
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 3,000, Empowered Attack Bonus: 158, Stab Defence Bonus: 341, Slash Defence Bonus: 305, Block Defence Bonus: 377, Crush Defence Bonus: 341, Accurate Defence Bonus: 89, Powerful Defence Bonus: 125, Long-Range Defence Bonus: 97, Empowered Defence Bonus: 67, Focused Defence Bonus: 154, Spell Max Hit: 193, Power rating (Normal Damage): 1,931, Protection rating (Normal Damage): 446
- Nơi xuất hiện: [Act 2 - The Sunken Tower](areas.md#act-2-the-sunken-tower) (area)
- Special attacks:
  - [Toxic Powder](attacks.md#toxic-powder) (15% mỗi lượt): 3× 60% normal damage (cách 400ms); on-hit: 30% Poison → mục tiêu
  - [Summon Rotten Skulls](attacks.md#summon-rotten-skulls) (15% mỗi lượt): 2× 65% normal damage (cách 500ms); on-hit: 5% Poison → mục tiêu
  - [Soulblast](attacks.md#soulblast) (15% mỗi lượt): 100% normal damage + 8% HP hiện tại (Defender)
- Passives:
  - **Magic Vulnerable**: Immune to Melee; Immune to Ranged
- Tiền rơi: –
- Guaranteed drops: 1× [Amalgamation Ashes](../items/README.md)
- Drop table: _(không có)_

### Melee Amalgamation

- Combat lv **67**, HP **1,150**, tốc độ đánh 3.2s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 309
- Armour 0, Ward 0, Power rating 1,917, Protection rating 475
- Skill levels: Hitpoints 115, Attack 78, Strength 78, Defence 67, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 3,200, Slash Attack Bonus: 110, Melee Strength Bonus: 141, Stab Defence Bonus: 98, Slash Defence Bonus: 215, Block Defence Bonus: 226, Crush Defence Bonus: 72, Accurate Defence Bonus: 635, Powerful Defence Bonus: 398, Long-Range Defence Bonus: 746, Empowered Defence Bonus: 461, Focused Defence Bonus: 221, Power rating (Normal Damage): 1,917, Protection rating (Normal Damage): 475
- Nơi xuất hiện: [Act 2 - The Sunken Tower](areas.md#act-2-the-sunken-tower) (area)
- Special attacks:
  - [Toxic Razors](attacks.md#toxic-razors) (15% mỗi lượt): 2× 70% normal damage (cách 300ms); on-hit: 30% Poison → mục tiêu
  - [Phantasm Strike](attacks.md#phantasm-strike) (15% mỗi lượt): 2× 100% normal damage (cách 300ms); pre-hit: Phantasm (2 lượt) → bản thân
  - [Twisted Armour](attacks.md#twisted-armour) (15% mỗi lượt): 0% normal damage; pre-hit: Twisted Armour (3 lượt) → bản thân; on-hit: 0% Bleed → mục tiêu
- Passives:
  - **Melee Vulnerable**: Immune to Ranged; Immune to Magic
- Tiền rơi: –
- Guaranteed drops: 1× [Amalgamation Ashes](../items/README.md)
- Drop table: _(không có)_

### Ranged Amalgamation

- Combat lv **67**, HP **1,050**, tốc độ đánh 3s, damage type Normal, element Neutral
- Max hit: Ranged/Powerful: 304
- Armour 0, Ward 0, Power rating 1,931, Protection rating 446
- Skill levels: Hitpoints 105, Attack 1, Strength 1, Defence 67, Ranged 105, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 3,000, Powerful Attack Bonus: 192, Ranged Strength Bonus: 93, Stab Defence Bonus: 111, Slash Defence Bonus: 125, Block Defence Bonus: 161, Crush Defence Bonus: 125, Accurate Defence Bonus: 92, Powerful Defence Bonus: 107, Long-Range Defence Bonus: 0, Empowered Defence Bonus: 594, Focused Defence Bonus: 656, Power rating (Normal Damage): 1,931, Protection rating (Normal Damage): 446
- Nơi xuất hiện: [Act 2 - The Sunken Tower](areas.md#act-2-the-sunken-tower) (area)
- Special attacks:
  - [Infectious](attacks.md#infectious) (15% mỗi lượt): 2× 75% max hit (cách 500ms); on-hit: 10% Sting → mục tiêu, 10% Poison → mục tiêu
  - [Gull Wing](attacks.md#gull-wing) (15% mỗi lượt): 2× 85% normal damage (cách 600ms)
  - [Javelin Tosses](attacks.md#javelin-tosses) (15% mỗi lượt): 3× 70% normal damage (cách 250ms)
- Passives:
  - **Ranged Vulnerable**: Immune to Melee; Immune to Magic
- Tiền rơi: –
- Guaranteed drops: 1× [Amalgamation Ashes](../items/README.md)
- Drop table: _(không có)_

### Sand Mummy

- Combat lv **68**, HP **790**, tốc độ đánh 3s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 356
- Armour 0, Ward 0, Power rating 1,940, Protection rating 368
- Skill levels: Hitpoints 79, Attack 79, Strength 78, Defence 69, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 3,000, Stab Defence Bonus: 169, Slash Attack Bonus: 134, Slash Defence Bonus: 356, Crush Defence Bonus: 403, Block Defence Bonus: 375, Accurate Defence Bonus: 422, Powerful Defence Bonus: 263, Long-Range Defence Bonus: 497, Empowered Defence Bonus: 303, Focused Defence Bonus: 142, Melee Strength Bonus: 173, Power rating (Normal Damage): 1,940, Protection rating (Normal Damage): 368
- Nơi xuất hiện: [Sea of Sand](areas.md#sea-of-sand) (area), [Shiftsand Ruins](dungeons.md#shiftsand-ruins) (dungeon)
- Special attacks:
  - [Sand Slam](attacks.md#sand-slam) (25% mỗi lượt): 100% max hit; on-hit: Blinded (2 lượt) → mục tiêu
- Tiền rơi: 110–425 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Silver Ruby Ring](../items/README.md) | 1 | 6/27 | 10% | 2.222% |
| [Silver Ruby Amulet](../items/README.md) | 1 | 5/27 | 10% | 1.852% |
| [Silver Emerald Ring](../items/README.md) | 1 | 5/27 | 10% | 1.852% |
| [Silver Emerald Amulet](../items/README.md) | 1 | 4/27 | 10% | 1.481% |
| [Silver Diamond Ring](../items/README.md) | 1 | 4/27 | 10% | 1.481% |
| [Silver Diamond Amulet](../items/README.md) | 1 | 3/27 | 10% | 1.111% |

### Talm

- Combat lv **69**, HP **6,500**, tốc độ đánh 2.8s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 530
- Armour 0, Ward 0, Power rating 1,977, Protection rating 850
- Skill levels: Hitpoints 650, Attack 83, Strength 78, Defence 69, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,800, Slash Attack Bonus: 277, Melee Strength Bonus: 290, Stab Defence Bonus: 524, Slash Defence Bonus: 632, Block Defence Bonus: 643, Block Defence Bonus: 659, Accurate Defence Bonus: 670, Powerful Defence Bonus: 578, Long-Range Defence Bonus: 713, Empowered Defence Bonus: 600, Focused Defence Bonus: 375, Power rating (Normal Damage): 1,977, Protection rating (Normal Damage): 850
- Nơi xuất hiện: [Act 2 - The Sunken Tower](areas.md#act-2-the-sunken-tower) (area)
- Special attacks:
  - [Tearing Flurry](attacks.md#tearing-flurry) (45% mỗi lượt): 4× 75% normal damage (cách 250ms); on-hit: 50% Bleed → mục tiêu, 40% Deep Wound (1 stack) → mục tiêu
  - [Frenzy](attacks.md#frenzy) (5% mỗi lượt): 100% max hit; pre-hit: Haste (2 lượt) → bản thân, Rage (1 stack) → bản thân, Accurate (2 lượt) → bản thân
- Passives:
  - **FleshMending**: gây FleshMending lên bản thân (đầu trận); 40% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: 1× [Mending Flesh](../items/README.md)
- Drop table: _(không có)_

### Glowing Jellyfish

- Combat lv **70**, HP **800**, tốc độ đánh 3s, damage type Normal, element Water
- Max hit: Magic/Focused: 301
- Armour 0, Ward 0, Power rating 1,993, Protection rating 374
- Skill levels: Hitpoints 80, Attack 1, Strength 1, Defence 70, Ranged 1, Magic 108
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 3,000, Stab Defence Bonus: 317, Slash Defence Bonus: 354, Crush Defence Bonus: 168, Block Defence Bonus: 354, Accurate Defence Bonus: 93, Powerful Defence Bonus: 56, Long-Range Defence Bonus: 131, Empowered Defence Bonus: 304, Focused Attack Bonus: 163, Focused Defence Bonus: 350, Spell Max Hit: 195, Power rating (Normal Damage): 1,993, Protection rating (Normal Damage): 374
- Nơi xuất hiện: [Glowing Depths](areas.md#glowing-depths) (area)
- Special attacks:
  - [Luminous Flash](attacks.md#luminous-flash) (25% mỗi lượt): 100% normal damage; pre-hit: Blinded (3 lượt) → mục tiêu
- Passives:
  - **Stinger**: 30% gây Sting lên đối thủ (khi đánh trúng)
- Tiền rơi: 111–430 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Raw Glowing Jellyfish](../items/README.md) | 1 | 2/3 | 100% | 66.667% |
| [Raw Glowfin](../items/README.md) | 1–10 | 1/3 | 100% | 33.333% |

### King Oyadazminis

- Combat lv **70**, HP **10,000**, tốc độ đánh 3s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 381
- Armour 0, Ward 0, Power rating 2,011, Protection rating 862
- Skill levels: Hitpoints 1000, Attack 81, Strength 83, Defence 70, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 3,000, Slash Attack Bonus: 189, Melee Strength Bonus: 177, Stab Defence Bonus: 796, Slash Defence Bonus: 959, Block Defence Bonus: 975, Crush Defence Bonus: 1,000, Accurate Defence Bonus: 1,016, Powerful Defence Bonus: 877, Long-Range Defence Bonus: 1,081, Empowered Defence Bonus: 593, Focused Defence Bonus: 886, Power rating (Normal Damage): 2,011, Protection rating (Normal Damage): 862
- Nơi xuất hiện: –
- Special attacks:
  - [Grand Boast](attacks.md#grand-boast) (35% mỗi lượt): 100% normal damage; pre-hit: Dwarven Pride (1 stack) → bản thân
  - [Royal Beatdown](attacks.md#royal-beatdown) (25% mỗi lượt): 3× 80% normal damage (cách 300ms); 100% max hit; on-hit: 20% Staggered (2 lượt) → mục tiêu
  - [Grandiose Charge](attacks.md#grandiose-charge) (15% mỗi lượt): 100% normal damage; pre-hit: Rage (1 stack) → bản thân
- Passives:
  - **Dwarven Pride**: gây Dwarven Pride lên bản thân (khi bị đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Sand Nomad Warrior

- Combat lv **70**, HP **860**, tốc độ đánh 2.4s, damage type Normal, element Air
- Max hit: Melee/Slash: 343
- Armour 0, Ward 0, Power rating 2,004, Protection rating 399
- Skill levels: Hitpoints 86, Attack 82, Strength 82, Defence 69, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Defence Bonus: 172, Slash Attack Bonus: 136, Slash Defence Bonus: 362, Crush Defence Bonus: 410, Block Defence Bonus: 381, Accurate Defence Bonus: 429, Powerful Defence Bonus: 267, Long-Range Defence Bonus: 505, Empowered Defence Bonus: 308, Focused Defence Bonus: 145, Melee Strength Bonus: 155, Power rating (Normal Damage): 2,004, Protection rating (Normal Damage): 399
- Nơi xuất hiện: [Desert Plains](areas.md#desert-plains) (area)
- Special attacks:
  - [Sand Slashes](attacks.md#sand-slashes) (25% mỗi lượt): 2× 75% normal damage (cách 300ms); on-hit: Exposed (2 lượt) → mục tiêu
- Passives:
  - **Sand Covered**: gây Blind (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 119–460 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Adamant Shield](../items/README.md) | 1–2 | 30/66 | 20% | 9.091% |
| [Rune Shield](../items/README.md) | 1–2 | 20/66 | 20% | 6.061% |
| [Dawnsteel Shield](../items/README.md) | 1–2 | 10/66 | 20% | 3.03% |
| [Dragon Shield](../items/README.md) | 1–2 | 5/66 | 20% | 1.515% |
| [Sand Covered Belt](../items/README.md) | 1 | 1/66 | 20% | 0.303% |

### Sea Drake

- Combat lv **70**, HP **1,220**, tốc độ đánh 2.6s, damage type Normal, element Water
- Max hit: Melee/Slash: 343
- Armour 0, Ward 0, Power rating 2,011, Protection rating 496
- Skill levels: Hitpoints 122, Attack 82, Strength 82, Defence 70, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,600, Slash Attack Bonus: 115, Melee Strength Bonus: 155, Stab Defence Bonus: 272, Slash Defence Bonus: 563, Block Defence Bonus: 592, Crush Defence Bonus: 635, Accurate Defence Bonus: 664, Powerful Defence Bonus: 417, Long-Range Defence Bonus: 781, Empowered Defence Bonus: 483, Focused Defence Bonus: 232, Power rating (Normal Damage): 2,011, Protection rating (Normal Damage): 496
- Nơi xuất hiện: [Sea Cliffside](areas.md#sea-cliffside) (area)
- Special attacks:
  - [Slicing Wingbash](attacks.md#slicing-wingbash) (25% mỗi lượt): 2× 100% normal damage (cách 450ms); on-hit: Exposed (2 lượt) → mục tiêu, 30% Bleed → mục tiêu
  - [Dive](attacks.md#dive) (10% mỗi lượt): 100% normal damage; 100% max hit (cách 1800ms); pre-hit: Vanished (1 lượt) → bản thân
- Passives:
  - **Wind Rider**: gây Wind Rider lên bản thân (khi tấn công)
- Tiền rơi: 183–813 Gold Pieces
- Guaranteed drops: 1× [Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Rune Gloves](../items/README.md) | 1 | 250/661 | 100% | 37.821% |
| [Rune Boots](../items/README.md) | 1 | 150/661 | 100% | 22.693% |
| [Raw Sea Bass](../items/README.md) | 1–4 | 120/661 | 100% | 18.154% |
| [Dawnsteel Scimitar](../items/README.md) | 1 | 65/661 | 100% | 9.834% |
| [Amulet of Melee](../items/README.md) | 1 | 45/661 | 100% | 6.808% |
| [Dawnsteel Platebody](../items/README.md) | 1 | 30/661 | 100% | 4.539% |
| [Sea Drake Helmet](../items/README.md) | 1 | 1/661 | 100% | 0.151% |

### Blackstone Golem

- Combat lv **71**, HP **780**, tốc độ đánh 3.1s, damage type Normal, element Fire
- Max hit: Melee/Crush: 355
- Armour 100, Ward 0, Power rating 2,038, Protection rating 374
- Skill levels: Hitpoints 78, Attack 83, Strength 84, Defence 70, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,100, Stab Defence Bonus: 209, Slash Defence Bonus: 83, Crush Attack Bonus: 139, Crush Defence Bonus: 184, Block Defence Bonus: 260, Accurate Defence Bonus: 83, Powerful Defence Bonus: 184, Long-Range Defence Bonus: 133, Empowered Defence Bonus: 67, Focused Defence Bonus: 152, Melee Strength Bonus: 158, Armour: 100, Power rating (Normal Damage): 2,038, Protection rating (Normal Damage): 374
- Nơi xuất hiện: [Blackstone Basin](areas.md#blackstone-basin) (area), [Blackstone Gauntlet](dungeons.md#blackstone-gauntlet) (dungeon)
- Special attacks:
  - [Steam Eruption](attacks.md#steam-eruption) (25% mỗi lượt): 3× 60% normal damage (cách 400ms)
- Passives:
  - **Burning Body**: 30% gây Burn lên đối thủ (khi đánh trúng); 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 109–420 Gold Pieces
- Guaranteed drops: 1× [Blessed Iron Core](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blackstone Powder](../items/README.md) | 50–80 | 2,100/6,002 | 100% | 34.988% |
| [Runite Ore](../items/README.md) | 9–18 | 1,200/6,002 | 100% | 19.993% |
| [Blackstone](../items/README.md) | 12–18 | 1,200/6,002 | 100% | 19.993% |
| [Coal](../items/README.md) | 8–12 | 900/6,002 | 100% | 14.995% |
| [Dragonite Ore](../items/README.md) | 10–13 | 300/6,002 | 100% | 4.998% |
| [Blackstone Golem Core](../items/README.md) | 1 | 300/6,002 | 100% | 4.998% |
| [Map to Dense Cave](../items/README.md) | 1 | 2/6,002 | 100% | 0.033% |

### Glowing Lurker

- Combat lv **71**, HP **830**, tốc độ đánh 2.7s, damage type Normal, element Neutral
- Max hit: Melee/Block: 328
- Armour 0, Ward 0, Power rating 2,018, Protection rating 379
- Skill levels: Hitpoints 83, Attack 82, Strength 82, Defence 71, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Defence Bonus: 359, Slash Defence Bonus: 208, Crush Defence Bonus: 133, Block Attack Bonus: 124, Block Defence Bonus: 284, Accurate Defence Bonus: 321, Powerful Defence Bonus: 170, Long-Range Defence Bonus: 359, Empowered Defence Bonus: 110, Focused Defence Bonus: 239, Melee Strength Bonus: 145, Power rating (Normal Damage): 2,018, Protection rating (Normal Damage): 379
- Nơi xuất hiện: [Glowing Depths](areas.md#glowing-depths) (area)
- Special attacks:
  - [Glowing Lurker](attacks.md#glowing-lurker) (25% mỗi lượt): 100% normal damage; pre-hit: Evasive (3 lượt) → bản thân
- Tiền rơi: 115–445 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Raw Sea Bass](../items/README.md) | 1–3 | 300/601 | 75% | 37.438% |
| [Raw Lionfish](../items/README.md) | 1–3 | 150/601 | 75% | 18.719% |
| [Giant Fish Bait](../items/README.md) | 1–3 | 150/601 | 75% | 18.719% |
| [Glowing Lurker Cape](../items/README.md) | 1 | 1/601 | 75% | 0.125% |

### Glowsquid

- Combat lv **72**, HP **880**, tốc độ đánh 2.8s, damage type Normal, element Water
- Max hit: Magic/Focused: 304
- Armour 0, Ward 0, Power rating 2,048, Protection rating 416
- Skill levels: Hitpoints 88, Attack 1, Strength 1, Defence 72, Ranged 1, Magic 111
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 326, Slash Defence Bonus: 364, Crush Defence Bonus: 173, Block Defence Bonus: 364, Accurate Defence Bonus: 96, Powerful Defence Bonus: 58, Long-Range Defence Bonus: 135, Empowered Defence Bonus: 312, Focused Attack Bonus: 167, Focused Defence Bonus: 360, Spell Max Hit: 195, Power rating (Normal Damage): 2,048, Protection rating (Normal Damage): 416
- Nơi xuất hiện: [Glowing Depths](areas.md#glowing-depths) (area), [Glowsquid Caverns](dungeons.md#glowsquid-caverns) (dungeon)
- Special attacks:
  - [Mesmerizing Glow](attacks.md#mesmerizing-glow) (25% mỗi lượt): 100% normal damage; on-hit: 15% Sleep (2 lượt) → mục tiêu
- Passives:
  - **Hypnotic**: 10% gây Sleep (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 122–470 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Sleepstone](../items/README.md) | 3–5 | 320/501 | 50% | 31.936% |
| [Raw Glowing Squid](../items/README.md) | 1 | 120/501 | 50% | 11.976% |
| [Silver Diamond Amulet](../items/README.md) | 1 | 60/501 | 50% | 5.988% |
| [Mesmerizing Wand](../items/README.md) | 1 | 1/501 | 50% | 0.1% |

### Glowing Eel

- Combat lv **73**, HP **930**, tốc độ đánh 2.6s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 334
- Armour 0, Ward 0, Power rating 2,077, Protection rating 421
- Skill levels: Hitpoints 93, Attack 85, Strength 84, Defence 73, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 331, Slash Defence Bonus: 137, Crush Attack Bonus: 118, Crush Defence Bonus: 292, Block Defence Bonus: 408, Accurate Defence Bonus: 137, Powerful Defence Bonus: 292, Long-Range Defence Bonus: 214, Empowered Defence Bonus: 114, Focused Defence Bonus: 246, Melee Strength Bonus: 145, Power rating (Normal Damage): 2,077, Protection rating (Normal Damage): 421
- Nơi xuất hiện: [Glowing Depths](areas.md#glowing-depths) (area)
- Special attacks:
  - [Shocking Nova](attacks.md#shocking-nova) (25% mỗi lượt): 100% normal damage; on-hit: 60% Stun (2 lượt) → mục tiêu
- Tiền rơi: 128–495 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Dawnsteel Defender](../items/README.md) | 1 | 200/401 | 50% | 24.938% |
| [Dragon Defender](../items/README.md) | 1 | 100/401 | 50% | 12.469% |
| [Raw Tuna](../items/README.md) | 1–3 | 100/401 | 50% | 12.469% |
| [Shocking Nova Defender](../items/README.md) | 1 | 1/401 | 50% | 0.125% |

### Hypnotic Glowsquid

- Combat lv **73**, HP **980**, tốc độ đánh 2.8s, damage type Normal, element Water
- Max hit: Magic/Focused: 306
- Armour 0, Ward 0, Power rating 2,082, Protection rating 453
- Skill levels: Hitpoints 98, Attack 1, Strength 1, Defence 73, Ranged 1, Magic 113
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 331, Slash Defence Bonus: 370, Crush Defence Bonus: 176, Block Defence Bonus: 370, Accurate Defence Bonus: 98, Powerful Defence Bonus: 59, Long-Range Defence Bonus: 137, Empowered Defence Bonus: 317, Focused Attack Bonus: 170, Focused Defence Bonus: 365, Spell Max Hit: 195, Power rating (Normal Damage): 2,082, Protection rating (Normal Damage): 453
- Nơi xuất hiện: [Glowing Depths](areas.md#glowing-depths) (area), [Glowsquid Caverns](dungeons.md#glowsquid-caverns) (dungeon)
- Special attacks:
  - [Hypnotic Dance](attacks.md#hypnotic-dance) (25% mỗi lượt): 100% normal damage; pre-hit: Haste (2 lượt) → bản thân; on-hit: 10% Sleep (2 lượt) → mục tiêu
- Passives:
  - **Hypnotic**: 10% gây Sleep (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 135–520 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Water Rune](../items/README.md) | 10–20 | 300/526 | 50% | 28.517% |
| [Raw Glowing Squid](../items/README.md) | 1–5 | 85/526 | 50% | 8.08% |
| [Water Fury Wand](../items/README.md) | 1 | 50/526 | 50% | 4.753% |
| [Sleepstone](../items/README.md) | 25–50 | 50/526 | 50% | 4.753% |
| [Water Fury Staff](../items/README.md) | 1 | 40/526 | 50% | 3.802% |
| [Waking Helmet](../items/README.md) | 1 | 1/526 | 50% | 0.095% |

### Sand Drake

- Combat lv **73**, HP **910**, tốc độ đánh 2.4s, damage type Normal, element Earth
- Max hit: Melee/Block: 390
- Armour 0, Ward 0, Power rating 2,077, Protection rating 421
- Skill levels: Hitpoints 91, Attack 85, Strength 84, Defence 73, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Defence Bonus: 479, Slash Defence Bonus: 280, Crush Defence Bonus: 181, Block Attack Bonus: 152, Block Defence Bonus: 380, Accurate Defence Bonus: 429, Powerful Defence Bonus: 230, Long-Range Defence Bonus: 479, Empowered Defence Bonus: 152, Focused Defence Bonus: 323, Melee Strength Bonus: 180, Power rating (Normal Damage): 2,077, Protection rating (Normal Damage): 421
- Nơi xuất hiện: [Sea of Sand](areas.md#sea-of-sand) (area)
- Special attacks:
  - [Sand Glider](attacks.md#sand-glider) (25% mỗi lượt): 100% normal damage; pre-hit: Haste (2 lượt) → bản thân
- Tiền rơi: 126–485 Gold Pieces
- Guaranteed drops: 1× [Small Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Rune Boots](../items/README.md) | 1 | 85/341 | 65% | 16.202% |
| [Hard Elk Leather Boots](../items/README.md) | 1 | 85/341 | 65% | 16.202% |
| [Mud Wizard Boots](../items/README.md) | 1 | 85/341 | 65% | 16.202% |
| [Sand Drake Scale](../items/README.md) | 5–10 | 85/341 | 65% | 16.202% |
| [Sand Glider Boots](../items/README.md) | 1 | 1/341 | 65% | 0.191% |

### Disorientating Glowsquid

- Combat lv **74**, HP **1,250**, tốc độ đánh 2.8s, damage type Normal, element Water
- Max hit: Magic/Focused: 311
- Armour 0, Ward 0, Power rating 2,116, Protection rating 556
- Skill levels: Hitpoints 125, Attack 1, Strength 1, Defence 74, Ranged 1, Magic 115
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 336, Slash Defence Bonus: 375, Crush Defence Bonus: 178, Block Defence Bonus: 375, Accurate Defence Bonus: 100, Powerful Defence Bonus: 60, Long-Range Defence Bonus: 139, Empowered Defence Bonus: 322, Focused Attack Bonus: 172, Focused Defence Bonus: 371, Spell Max Hit: 197, Power rating (Normal Damage): 2,116, Protection rating (Normal Damage): 556
- Nơi xuất hiện: [Glowsquid Caverns](dungeons.md#glowsquid-caverns) (dungeon)
- Special attacks:
  - [Mesmerizing Glow](attacks.md#mesmerizing-glow) (15% mỗi lượt): 100% normal damage; on-hit: 15% Sleep (2 lượt) → mục tiêu
  - [Luminous Flash](attacks.md#luminous-flash) (15% mỗi lượt): 100% normal damage; pre-hit: Blinded (3 lượt) → mục tiêu
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Magmor, the Molten Behemoth

- Combat lv **74**, HP **2,000**, tốc độ đánh 3.6s, damage type Normal, element Fire
- Max hit: Melee/Crush: 363
- Armour 110, Ward 0, Power rating 2,107, Protection rating 886
- Skill levels: Hitpoints 200, Attack 87, Strength 86, Defence 72, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,600, Stab Defence Bonus: 249, Slash Defence Bonus: 100, Crush Attack Bonus: 178, Crush Defence Bonus: 219, Block Defence Bonus: 308, Accurate Defence Bonus: 100, Powerful Defence Bonus: 219, Long-Range Defence Bonus: 160, Empowered Defence Bonus: 82, Focused Defence Bonus: 182, Melee Strength Bonus: 159, Armour: 110, Power rating (Normal Damage): 2,107, Protection rating (Normal Damage): 886
- Nơi xuất hiện: [Blackstone Gauntlet](dungeons.md#blackstone-gauntlet) (dungeon)
- Special attacks:
  - [Steam Shooter](attacks.md#steam-shooter) (20% mỗi lượt): 4× 45% normal damage (cách 300ms)
  - [Steam Release](attacks.md#steam-release) (20% mỗi lượt): 100% normal damage; pre-hit: Steam Release → bản thân
- Passives:
  - **Burning Body**: 30% gây Burn lên đối thủ (khi đánh trúng); 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Sand Nomad Mage

- Combat lv **74**, HP **990**, tốc độ đánh 2.8s, damage type Normal, element Earth
- Max hit: Magic/Empowered: 367
- Armour 0, Ward 0, Power rating 2,123, Protection rating 453
- Skill levels: Hitpoints 99, Attack 1, Strength 1, Defence 73, Ranged 1, Magic 116
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 484, Slash Defence Bonus: 434, Crush Defence Bonus: 484, Block Defence Bonus: 535, Accurate Defence Bonus: 132, Powerful Defence Bonus: 183, Long-Range Defence Bonus: 142, Empowered Attack Bonus: 206, Empowered Defence Bonus: 480, Focused Defence Bonus: 542, Spell Max Hit: 232, Power rating (Normal Damage): 2,123, Protection rating (Normal Damage): 453
- Nơi xuất hiện: [Desert Plains](areas.md#desert-plains) (area)
- Special attacks:
  - [Sand Swell](attacks.md#sand-swell) (25% mỗi lượt): 3× 90% normal damage (cách 300ms); on-hit: Blinded (2 lượt) → mục tiêu
- Passives:
  - **Sand Covered**: gây Blind (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 136–525 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Death Rune](../items/README.md) | 30–60 | 30/91 | 25% | 8.242% |
| [Desert Spice Jar](../items/README.md) | 500–1,000 | 16/91 | 25% | 4.396% |
| [Decay Rune](../items/README.md) | 30–60 | 15/91 | 25% | 4.121% |
| [Air Rune](../items/README.md) | 60–120 | 12/91 | 25% | 3.297% |
| [Earth Rune](../items/README.md) | 60–120 | 12/91 | 25% | 3.297% |
| [Sand Crystal](../items/README.md) | 400–800 | 5/91 | 25% | 1.374% |
| [Enchanted Sand Orb](../items/README.md) | 1 | 1/91 | 25% | 0.275% |

### Mesmeris, the Slumbering Princess

- Combat lv **75**, HP **3,750**, tốc độ đánh 2.8s, damage type Normal, element Water
- Max hit: Magic/Focused: 314
- Armour 0, Ward 0, Power rating 2,151, Protection rating 923
- Skill levels: Hitpoints 375, Attack 1, Strength 1, Defence 75, Ranged 1, Magic 117
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 511, Slash Defence Bonus: 569, Crush Defence Bonus: 275, Block Defence Bonus: 569, Accurate Defence Bonus: 158, Powerful Defence Bonus: 99, Long-Range Defence Bonus: 217, Empowered Defence Bonus: 492, Focused Attack Bonus: 262, Focused Defence Bonus: 565, Spell Max Hit: 198, Power rating (Normal Damage): 2,151, Protection rating (Normal Damage): 923
- Nơi xuất hiện: [Glowsquid Caverns](dungeons.md#glowsquid-caverns) (dungeon)
- Special attacks:
  - [Hypnosis](attacks.md#hypnosis) (25% mỗi lượt): 3× 43% normal damage (cách 650ms); on-hit: 20% Sleep (2 lượt) → mục tiêu
  - [Hypnotic Dance](attacks.md#hypnotic-dance) (25% mỗi lượt): 100% normal damage; pre-hit: Haste (2 lượt) → bản thân; on-hit: 10% Sleep (2 lượt) → mục tiêu
- Passives:
  - **Hypnotic**: 10% gây Sleep (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Red Dragon

- Combat lv **75**, HP **1,300**, tốc độ đánh 2.6s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 379
- Armour 0, Ward 0, Power rating 2,137, Protection rating 563
- Skill levels: Hitpoints 130, Attack 1, Strength 1, Defence 75, Ranged 116, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 165, Slash Defence Bonus: 186, Crush Defence Bonus: 186, Block Defence Bonus: 237, Accurate Defence Bonus: 339, Powerful Attack Bonus: 253, Powerful Defence Bonus: 390, Long-Range Defence Bonus: 288, Empowered Defence Bonus: 859, Focused Defence Bonus: 947, Ranged Strength Bonus: 116, Power rating (Normal Damage): 2,137, Protection rating (Normal Damage): 563
- Nơi xuất hiện: [Dragon's Pass](areas.md#dragon-s-pass) (area)
- Special attacks:
  - [Lesser Dragonbreath](attacks.md#lesser-dragonbreath) (25% mỗi lượt): 15× 15% normal damage (cách 150ms); on-hit: 40% Burn → mục tiêu
- Passives:
  - **Dragonscales**: +100% chance to ignore Burn
- Tiền rơi: 176–680 Gold Pieces
- Guaranteed drops: 1× [Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Red Dragonhide](../items/README.md) | 5–10 | 14/17 | 100% | 82.353% |
| [Small Red Dragonscale](../items/README.md) | 1 | 2/17 | 100% | 11.765% |
| [Dragon Bone Casing](../items/README.md) | 150–300 | 1/17 | 100% | 5.882% |

### Wind Drifter

- Combat lv **76**, HP **800**, tốc độ đánh 2.3s, damage type Normal, element Air
- Max hit: Ranged/Long-Range: 345
- Armour 0, Ward 0, Power rating 2,178, Protection rating 400
- Skill levels: Hitpoints 80, Attack 1, Strength 1, Defence 75, Ranged 119, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,300, Stab Defence Bonus: 167, Slash Defence Bonus: 136, Crush Defence Bonus: 188, Block Defence Bonus: 188, Accurate Defence Bonus: 135, Powerful Defence Bonus: 201, Long-Range Attack Bonus: 256, Long-Range Defence Bonus: 157, Empowered Defence Bonus: 956, Focused Defence Bonus: 867, Ranged Strength Bonus: 96, Power rating (Normal Damage): 2,178, Protection rating (Normal Damage): 400
- Nơi xuất hiện: [Windy Plains](areas.md#windy-plains) (area)
- Special attacks:
  - [Gust](attacks.md#gust) (25% mỗi lượt): 4× 28.5% normal damage (cách 350ms)
- Passives:
  - **Ranged Vulnerable**: Immune to Melee; Immune to Magic
- Tiền rơi: 111–430 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Glitter Dust](../items/README.md) | 15–30 | 350/573 | 100% | 61.082% |
| [Ranged Potion P2-A](../items/README.md) | 25–50 | 200/573 | 100% | 34.904% |
| [Larx Herb Seed](../items/README.md) | 1 | 22/573 | 100% | 3.839% |
| [Wind Drifter Amulet](../items/README.md) | 1 | 1/573 | 100% | 0.175% |

### Sand Sentinel

- Combat lv **77**, HP **930**, tốc độ đánh 2.8s, damage type Normal, element Earth
- Max hit: Magic/Empowered: 403
- Armour 0, Ward 15, Power rating 2,192, Protection rating 444
- Skill levels: Hitpoints 93, Attack 1, Strength 1, Defence 77, Ranged 1, Magic 119
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 505, Slash Defence Bonus: 453, Crush Defence Bonus: 505, Block Defence Bonus: 558, Accurate Defence Bonus: 139, Powerful Defence Bonus: 191, Long-Range Defence Bonus: 149, Empowered Attack Bonus: 213, Empowered Defence Bonus: 501, Focused Defence Bonus: 566, Maximum Ward: 15, Spell Max Hit: 252, Power rating (Normal Damage): 2,192, Protection rating (Normal Damage): 444
- Nơi xuất hiện: [Sea of Sand](areas.md#sea-of-sand) (area), [Shiftsand Ruins](dungeons.md#shiftsand-ruins) (dungeon)
- Special attacks:
  - [Sand Waves](attacks.md#sand-waves) (25% mỗi lượt): 4× 52% normal damage (cách 600ms); on-hit: 5% Quicksand → mục tiêu
- Tiền rơi: 114–440 Gold Pieces
- Guaranteed drops: 1× [Blessed Iron Core](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Sandstone](../items/README.md) | 6–12 | 70/146 | 50% | 23.973% |
| [Clay](../items/README.md) | 6–12 | 45/146 | 50% | 15.411% |
| [Silver Bar](../items/README.md) | 6–12 | 30/146 | 50% | 10.274% |
| [Sand Waves Wand](../items/README.md) | 1 | 1/146 | 50% | 0.342% |

### Wind Elemental

- Combat lv **78**, HP **1,150**, tốc độ đánh 2.4s, damage type Normal, element Air
- Max hit: Magic/Focused: 463
- Armour 0, Ward 0, Power rating 2,212, Protection rating 552
- Skill levels: Hitpoints 115, Attack 1, Strength 1, Defence 78, Ranged 1, Magic 120
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,400, Focused Attack Bonus: 216, Spell Max Hit: 289, Stab Defence Bonus: 686, Slash Defence Bonus: 765, Block Defence Bonus: 765, Crush Defence Bonus: 373, Accurate Defence Bonus: 80, Powerful Defence Bonus: 47, Long-Range Defence Bonus: 112, Empowered Defence Bonus: 530, Focused Defence Bonus: 608, Power rating (Normal Damage): 2,212, Protection rating (Normal Damage): 552
- Nơi xuất hiện: [Windy Plains](areas.md#windy-plains) (area)
- Special attacks:
  - [Wind Barrier](attacks.md#wind-barrier) (25% mỗi lượt): 100% normal damage; pre-hit: Wind Barrier (2 lượt) → bản thân
- Passives:
  - **Windmaker**: 25% gây Haste (2 lượt) lên bản thân (khi bị đánh trúng); 25% gây Slowed (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 173–768 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Air Rune](../items/README.md) | 4–8 | 350/759 | 100% | 46.113% |
| [Decay Rune](../items/README.md) | 3–6 | 240/759 | 100% | 31.621% |
| [Glitter Dust](../items/README.md) | 20–40 | 150/759 | 100% | 19.763% |
| [Elemental Wizard Boots](../items/README.md) | 1 | 18/759 | 100% | 2.372% |
| [Wind Barrier Ring](../items/README.md) | 1 | 1/759 | 100% | 0.132% |

### Baby Wurm

- Combat lv **79**, HP **2,200**, tốc độ đánh 3s, damage type Normal, element Earth
- Max hit: Melee/Crush: 514
- Armour 130, Ward 0, Power rating 2,263, Protection rating 810
- Skill levels: Hitpoints 220, Attack 92, Strength 92, Defence 80, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,000, Stab Defence Bonus: 235, Slash Defence Bonus: 94, Crush Attack Bonus: 154, Crush Defence Bonus: 207, Block Defence Bonus: 292, Accurate Defence Bonus: 94, Powerful Defence Bonus: 207, Long-Range Defence Bonus: 151, Empowered Defence Bonus: 77, Focused Defence Bonus: 172, Melee Strength Bonus: 235, Armour: 130, Power rating (Normal Damage): 2,263, Protection rating (Normal Damage): 810
- Nơi xuất hiện: [Sea of Sand](areas.md#sea-of-sand) (area), [Wurm Hunt](dungeons.md#wurm-hunt) (dungeon)
- Special attacks:
  - [Sand Glider](attacks.md#sand-glider) (25% mỗi lượt): 100% normal damage; pre-hit: Haste (2 lượt) → bản thân
  - [Sand Devour](attacks.md#sand-devour) (25% mỗi lượt): 10× 40% normal damage (cách 400ms)
- Passives:
  - **Sandstorm**: gây Sandstorm lên đối thủ (ở lần tấn công đầu tiên); gây Blinded (690 lượt) lên đối thủ (ở lần tấn công đầu tiên)
- Tiền rơi: 267–1,030 Gold Pieces
- Guaranteed drops: 1× [Large Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Sandstone](../items/README.md) | 10–30 | 175/478 | 100% | 36.611% |
| [Dawnsteel Spear](../items/README.md) | 1 | 175/478 | 100% | 36.611% |
| [Dragon Spear](../items/README.md) | 1 | 125/478 | 100% | 26.151% |
| [Sandstorm Ring](../items/README.md) | 1 | 2/478 | 100% | 0.418% |
| [Wurm Lure](../items/README.md) | 1 | 1/478 | 100% | 0.209% |

### Dark Wizard

- Combat lv **79**, HP **900**, tốc độ đánh 2.8s, damage type Normal, element Fire
- Max hit: Magic/Empowered: 365
- Armour 0, Ward 15, Power rating 2,267, Protection rating 450
- Skill levels: Hitpoints 90, Attack 1, Strength 1, Defence 78, Ranged 1, Magic 124
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 399, Slash Defence Bonus: 357, Crush Defence Bonus: 399, Block Defence Bonus: 441, Accurate Defence Bonus: 107, Powerful Defence Bonus: 148, Long-Range Defence Bonus: 115, Empowered Attack Bonus: 184, Empowered Defence Bonus: 394, Focused Defence Bonus: 446, Maximum Ward: 15, Spell Max Hit: 225, Power rating (Normal Damage): 2,267, Protection rating (Normal Damage): 450
- Nơi xuất hiện: [Dreary Barrens](areas.md#dreary-barrens) (area)
- Special attacks:
  - [Debilitating Curse](attacks.md#debilitating-curse) (25% mỗi lượt): 100% normal damage; on-hit: Blinded (2 lượt) → mục tiêu, Exposed (2 lượt) → mục tiêu, Ensnared (2 lượt) → mục tiêu
- Tiền rơi: 160–615 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blood Rune](../items/README.md) | 30–60 | 80/163 | 40% | 19.632% |
| [Decay Rune](../items/README.md) | 30–60 | 55/163 | 40% | 13.497% |
| [Amulet of Magic](../items/README.md) | 1–4 | 17/163 | 40% | 4.172% |
| [Barrentoe Herb Seed](../items/README.md) | 1 | 8/163 | 40% | 1.963% |
| [Dark Wizard Focus](../items/README.md) | 1 | 2/163 | 40% | 0.491% |
| [Dark Wizard Cloak](../items/README.md) | 1 | 1/163 | 40% | 0.245% |

### Nightwing

- Combat lv **79**, HP **890**, tốc độ đánh 2.8s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 366
- Armour 40, Ward 0, Power rating 2,267, Protection rating 450
- Skill levels: Hitpoints 89, Attack 1, Strength 1, Defence 78, Ranged 124, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 91, Slash Defence Bonus: 47, Crush Defence Bonus: 91, Block Defence Bonus: 69, Accurate Attack Bonus: 222, Accurate Defence Bonus: 157, Powerful Defence Bonus: 113, Long-Range Defence Bonus: 201, Empowered Defence Bonus: 386, Focused Defence Bonus: 350, Ranged Strength Bonus: 100, Armour: 40, Power rating (Normal Damage): 2,267, Protection rating (Normal Damage): 450
- Nơi xuất hiện: [Dreary Barrens](areas.md#dreary-barrens) (area)
- Special attacks:
  - [Dark Flight](attacks.md#dark-flight) (25% mỗi lượt): 2× 100% normal damage (cách 2800ms); pre-hit: Haste (1 lượt) → bản thân; on-hit: 50% Stun → mục tiêu
- Tiền rơi: 160–615 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Emerald Bolts](../items/README.md) | 8–16 | 120/245 | 40% | 19.592% |
| [Diamond Bolts](../items/README.md) | 8–16 | 50/245 | 40% | 8.163% |
| [Elk Hide](../items/README.md) | 20–30 | 30/245 | 40% | 4.898% |
| [Caribou Hide](../items/README.md) | 20–30 | 20/245 | 40% | 3.265% |
| [Amulet of Ranged](../items/README.md) | 1–4 | 16/245 | 40% | 2.612% |
| [Barrentoe Herb Seed](../items/README.md) | 1 | 8/245 | 40% | 1.306% |
| [Nightwing Cloak](../items/README.md) | 1 | 1/245 | 40% | 0.163% |

### Vampire

- Combat lv **79**, HP **880**, tốc độ đánh 2.8s, damage type Normal, element Neutral
- Max hit: Melee/Stab: 362
- Armour 0, Ward 0, Power rating 2,267, Protection rating 450
- Skill levels: Hitpoints 88, Attack 93, Strength 93, Defence 78, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Attack Bonus: 137, Stab Defence Bonus: 315, Slash Defence Bonus: 349, Crush Defence Bonus: 190, Block Defence Bonus: 148, Accurate Defence Bonus: 232, Powerful Defence Bonus: 399, Long-Range Defence Bonus: 357, Empowered Defence Bonus: 267, Focused Defence Bonus: 124, Melee Strength Bonus: 144, Lifesteal: 0.1, Power rating (Normal Damage): 2,267, Protection rating (Normal Damage): 450
- Nơi xuất hiện: [Dreary Barrens](areas.md#dreary-barrens) (area)
- Special attacks:
  - [Vampire Bite](attacks.md#vampire-bite) (25% mỗi lượt): 100% normal damage; pre-hit: Drain (2 lượt) → bản thân
- Tiền rơi: 150–580 Gold Pieces
- Guaranteed drops: 1× [Blood Ashes](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Vampire Fang](../items/README.md) | 25–50 | 245/280 | 30% | 26.25% |
| [Amulet of Melee](../items/README.md) | 1–4 | 16/280 | 30% | 1.714% |
| [Gold Ruby Ring](../items/README.md) | 1–2 | 10/280 | 30% | 1.071% |
| [Barrentoe Herb Seed](../items/README.md) | 1 | 8/280 | 30% | 0.857% |
| [Vampire Cloak](../items/README.md) | 1 | 1/280 | 30% | 0.107% |

### Soulsmith Lieutenant

- Combat lv **80**, HP **11,000**, tốc độ đánh 2.1s, damage type Normal, element Air
- Max hit: Magic/Empowered: 500
- Armour 0, Ward 0, Power rating 2,295, Protection rating 984
- Skill levels: Hitpoints 1100, Attack 1, Strength 1, Defence 80, Ranged 1, Magic 125
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,100, Empowered Attack Bonus: 306, Stab Defence Bonus: 403, Slash Defence Bonus: 387, Block Defence Bonus: 419, Crush Defence Bonus: 403, Accurate Defence Bonus: 121, Powerful Defence Bonus: 306, Long-Range Defence Bonus: 293, Empowered Defence Bonus: 371, Focused Defence Bonus: 375, Spell Max Hit: 307, Power rating (Normal Damage): 2,295, Protection rating (Normal Damage): 984
- Nơi xuất hiện: –
- Special attacks:
  - [Soar](attacks.md#soar) (35% mỗi lượt): 100% normal damage; pre-hit: Smoke Body (1 stack) → bản thân; on-hit: Evasive (1 lượt) → bản thân
  - [Unrelenting Wind](attacks.md#unrelenting-wind) (25% mỗi lượt): 4× 80% normal damage (cách 200ms); on-hit: Haste (2 lượt) → bản thân
  - [Apparition Strikes](attacks.md#apparition-strikes) (15% mỗi lượt): 2× 100% max hit; pre-hit: Exposed (2 lượt) → bản thân
- Passives:
  - **Smoke Body**: gây Smoke Body (1 stack) lên bản thân (When Attack Evaded)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Starblighted Mage

- Combat lv **80**, HP **1,500**, tốc độ đánh 2.7s, damage type Normal, element Water
- Max hit: Magic/Empowered: 445
- Armour 0, Ward 0, Power rating 2,281, Protection rating 670
- Skill levels: Hitpoints 150, Attack 1, Strength 1, Defence 80, Ranged 1, Magic 124
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,700, Empowered Attack Bonus: 222, Stab Defence Bonus: 525, Slash Defence Bonus: 471, Block Defence Bonus: 580, Crush Defence Bonus: 525, Accurate Defence Bonus: 145, Powerful Defence Bonus: 199, Long-Range Defence Bonus: 156, Empowered Defence Bonus: 521, Focused Defence Bonus: 588, Spell Max Hit: 274, Power rating (Normal Damage): 2,281, Protection rating (Normal Damage): 670
- Nơi xuất hiện: [Moonscarred Crater](areas.md#moonscarred-crater) (area)
- Special attacks:
  - [Moon Ray](attacks.md#moon-ray) (25% mỗi lượt): 3× 40% normal damage (cách 450ms); on-hit: 10% Slowed (2 lượt) → mục tiêu, 5% Starblight → mục tiêu
- Passives:
  - **Starblighted**: 10% gây Starblight (1 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 202–780 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Astral Rune](../items/README.md) | 15–30 | 85/275 | 30% | 9.273% |
| [Decay Rune](../items/README.md) | 15–30 | 70/275 | 30% | 7.636% |
| [Starblight Powder Sack](../items/README.md) | 50–100 | 55/275 | 30% | 6% |
| [Super Magic Potion P1-A](../items/README.md) | 40–80 | 40/275 | 30% | 4.364% |
| [Elemental Wizard Hat](../items/README.md) | 1 | 24/275 | 30% | 2.618% |
| [Starblight Wand](../items/README.md) | 1 | 1/275 | 30% | 0.109% |

### Starblighted Marksman

- Combat lv **80**, HP **1,500**, tốc độ đánh 2.9s, damage type Normal, element Fire
- Max hit: Ranged/Accurate: 445
- Armour 0, Ward 0, Power rating 2,281, Protection rating 670
- Skill levels: Hitpoints 150, Attack 1, Strength 1, Defence 80, Ranged 124, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,900, Accurate Attack Bonus: 268, Ranged Strength Bonus: 136, Stab Defence Bonus: 253, Slash Defence Bonus: 145, Block Defence Bonus: 199, Crush Defence Bonus: 253, Accurate Defence Bonus: 417, Powerful Defence Bonus: 308, Long-Range Defence Bonus: 525, Empowered Defence Bonus: 1,010, Focused Defence Bonus: 917, Power rating (Normal Damage): 2,281, Protection rating (Normal Damage): 670
- Nơi xuất hiện: [Moonscarred Crater](areas.md#moonscarred-crater) (area)
- Special attacks:
  - [Fireball Rain](attacks.md#fireball-rain) (25% mỗi lượt): 4× 35% normal damage (cách 300ms); on-hit: 15% Burn → mục tiêu, 15% Starblight → mục tiêu
- Passives:
  - **Starblighted**: 10% gây Starblight (1 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 202–780 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Emerald Bolts](../items/README.md) | 15–25 | 85/275 | 30% | 9.273% |
| [Diamond Bolts](../items/README.md) | 10–20 | 70/275 | 30% | 7.636% |
| [Starblight Powder Sack](../items/README.md) | 50–100 | 55/275 | 30% | 6% |
| [Super Ranged Potion P1-A](../items/README.md) | 40–80 | 40/275 | 30% | 4.364% |
| [Caribou Leather Cowl](../items/README.md) | 1 | 24/275 | 30% | 2.618% |
| [Starblight Crossbow](../items/README.md) | 1 | 1/275 | 30% | 0.109% |

### Starblighted Warrior

- Combat lv **80**, HP **1,500**, tốc độ đánh 2.5s, damage type Normal, element Earth
- Max hit: Melee/Block: 446
- Armour 0, Ward 0, Power rating 2,281, Protection rating 670
- Skill levels: Hitpoints 150, Attack 93, Strength 93, Defence 80, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 2,500, Block Attack Bonus: 166, Melee Strength Bonus: 193, Stab Defence Bonus: 525, Slash Defence Bonus: 308, Block Attack Bonus: 417, Crush Defence Bonus: 199, Accurate Defence Bonus: 471, Powerful Defence Bonus: 253, Long-Range Defence Bonus: 525, Empowered Defence Bonus: 169, Focused Defence Bonus: 356, Power rating (Normal Damage): 2,281, Protection rating (Normal Damage): 670
- Nơi xuất hiện: [Moonscarred Crater](areas.md#moonscarred-crater) (area)
- Special attacks:
  - [Moon Shatter](attacks.md#moon-shatter) (25% mỗi lượt): 115% normal damage; on-hit: Armour Dent → mục tiêu, 5% Starblight → mục tiêu
- Passives:
  - **Starblighted**: 10% gây Starblight (1 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 202–780 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Dragon Sword](../items/README.md) | 1 | 85/275 | 30% | 9.273% |
| [Striped Mullet](../items/README.md) | 3–6 | 70/275 | 30% | 7.636% |
| [Starblight Powder Sack](../items/README.md) | 50–100 | 55/275 | 30% | 6% |
| [Super Melee Potion P1-A](../items/README.md) | 40–80 | 40/275 | 30% | 4.364% |
| [Dragon Helmet](../items/README.md) | 1 | 24/275 | 30% | 2.618% |
| [Starblight Sword](../items/README.md) | 1 | 1/275 | 30% | 0.109% |

### Dreadspine

- Combat lv **81**, HP **920**, tốc độ đánh 2.3s, damage type Normal, element Neutral
- Max hit: Ranged/Long-Range: 378
- Armour 50, Ward 0, Power rating 2,301, Protection rating 456
- Skill levels: Hitpoints 92, Attack 1, Strength 1, Defence 79, Ranged 126, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,300, Stab Defence Bonus: 62, Slash Defence Bonus: 48, Crush Defence Bonus: 71, Block Defence Bonus: 71, Accurate Defence Bonus: 137, Powerful Defence Bonus: 204, Long-Range Attack Bonus: 225, Long-Range Defence Bonus: 160, Empowered Defence Bonus: 392, Focused Defence Bonus: 354, Ranged Strength Bonus: 103, Armour: 50, Power rating (Normal Damage): 2,301, Protection rating (Normal Damage): 456
- Nơi xuất hiện: [Dreary Barrens](areas.md#dreary-barrens) (area)
- Special attacks:
  - [Dreadspine Volley](attacks.md#dreadspine-volley) (25% mỗi lượt): 4× 40% normal damage (cách 250ms); on-hit: 60% Poison → mục tiêu
- Passives:
  - **Poisonous**: +90% chance to ignore Poison; 50% gây Poison lên đối thủ (khi đánh trúng)
- Tiền rơi: 137–530 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Poisonous Sack](../items/README.md) | 80–160 | 65/177 | 40% | 14.689% |
| [Dragon Bone Arrow](../items/README.md) | 25–50 | 50/177 | 40% | 11.299% |
| [Dragon Bone Bolts](../items/README.md) | 25–50 | 30/177 | 40% | 6.78% |
| [Redwood Bow](../items/README.md) | 1–10 | 20/177 | 40% | 4.52% |
| [Barrentoe Herb Seed](../items/README.md) | 1 | 12/177 | 40% | 2.712% |

### Moongazer

- Combat lv **81**, HP **1,500**, tốc độ đánh 2.8s, damage type Normal, element Earth
- Max hit: Magic/Empowered: 451
- Armour 0, Ward 15, Power rating 235, Protection rating 537
- Skill levels: Hitpoints 150, Attack 1, Strength 1, Defence 81, Ranged 1, Magic 126
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Empowered Attack Bonus: 225, Spell Max Hit: 276, Stab Defence Bonus: 533, Slash Defence Bonus: 478, Block Defence Bonus: 588, Crush Defence Bonus: 533, Accurate Defence Bonus: 147, Powerful Defence Bonus: 202, Long-Range Defence Bonus: 158, Empowered Defence Bonus: 528, Focused Defence Bonus: 597, Maximum Ward: 15, Power rating (Normal Damage): 235, Protection rating (Normal Damage): 537
- Nơi xuất hiện: [Moonscarred Crater](areas.md#moonscarred-crater) (area)
- Special attacks:
  - [Nightwave](attacks.md#nightwave) (25% mỗi lượt): 2× 82.5% normal damage (cách 600ms); on-hit: 10% Starblight → mục tiêu, Off Balance → mục tiêu
- Passives:
  - **Starblighted**: 10% gây Starblight (1 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: 150–580 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Astral Rune](../items/README.md) | 20–40 | 110/265 | 30% | 12.453% |
| [Stardust](../items/README.md) | 5–10 | 66/265 | 30% | 7.472% |
| [Pure Essence](../items/README.md) | 15–30 | 55/265 | 30% | 6.226% |
| [Meteorite Ore](../items/README.md) | 5–10 | 33/265 | 30% | 3.736% |
| [Moongazer Spectacles](../items/README.md) | 1 | 1/265 | 30% | 0.113% |

### Zephyr

- Combat lv **81**, HP **1,250**, tốc độ đánh 2.3s, damage type Normal, element Air
- Max hit: Ranged/Powerful: 428
- Armour 0, Ward 0, Power rating 2,302, Protection rating 608
- Skill levels: Hitpoints 125, Attack 1, Strength 1, Defence 81, Ranged 125, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,300, Powerful Attack Bonus: 271, Ranged Strength Bonus: 127, Stab Defence Bonus: 274, Slash Defence Bonus: 307, Block Defence Bonus: 388, Crush Defence Bonus: 307, Accurate Defence Bonus: 219, Powerful Defence Bonus: 253, Long-Range Defence Bonus: 58, Empowered Defence Bonus: 795, Focused Defence Bonus: 876, Power rating (Normal Damage): 2,302, Protection rating (Normal Damage): 608
- Nơi xuất hiện: [Windy Plains](areas.md#windy-plains) (area)
- Special attacks:
  - [Wind Dance](attacks.md#wind-dance) (25% mỗi lượt): 100% normal damage; pre-hit: Wind Dance (2 lượt) → bản thân
- Passives:
  - **Windmaker**: 25% gây Haste (2 lượt) lên bản thân (khi bị đánh trúng); 25% gây Slowed (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 187–832 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Emerald Bolts](../items/README.md) | 5–15 | 250/586 | 100% | 42.662% |
| [Glitter Dust](../items/README.md) | 25–50 | 250/586 | 100% | 42.662% |
| [Feathers](../items/README.md) | 50–100 | 75/586 | 100% | 12.799% |
| [Diamond Bolts](../items/README.md) | 5–15 | 10/586 | 100% | 1.706% |
| [Wind Dance Charm](../items/README.md) | 1 | 1/586 | 100% | 0.171% |

### Elder Vampire

- Combat lv **82**, HP **1,200**, tốc độ đánh 2.4s, damage type Normal, element Neutral
- Max hit: Melee/Stab: 468
- Armour 0, Ward 0, Power rating 2,327, Protection rating 566
- Skill levels: Hitpoints 120, Attack 97, Strength 94, Defence 80, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Attack Bonus: 139, Stab Defence Bonus: 324, Slash Defence Bonus: 358, Crush Defence Bonus: 195, Block Defence Bonus: 153, Accurate Defence Bonus: 238, Powerful Defence Bonus: 409, Long-Range Defence Bonus: 366, Empowered Defence Bonus: 274, Focused Defence Bonus: 128, Melee Strength Bonus: 203, Lifesteal: 0.12, Power rating (Normal Damage): 2,327, Protection rating (Normal Damage): 566
- Nơi xuất hiện: [Dreary Barrens](areas.md#dreary-barrens) (area)
- Special attacks:
  - [Vampire Bite](attacks.md#vampire-bite) (25% mỗi lượt): 100% normal damage; pre-hit: Drain (2 lượt) → bản thân
  - [Debilitating Curse](attacks.md#debilitating-curse) (25% mỗi lượt): 100% normal damage; on-hit: Blinded (2 lượt) → mục tiêu, Exposed (2 lượt) → mục tiêu, Ensnared (2 lượt) → mục tiêu
- Tiền rơi: 163–630 Gold Pieces
- Guaranteed drops: 1× [Blood Ashes](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Vampire Fang](../items/README.md) | 60–120 | 150/323 | 30% | 13.932% |
| [Gold Bar](../items/README.md) | 15–30 | 80/323 | 30% | 7.43% |
| [Diamond](../items/README.md) | 12–20 | 62/323 | 30% | 5.759% |
| [Barrentoe Herb Seed](../items/README.md) | 1 | 30/323 | 30% | 2.786% |
| [Elder Vampire Ring](../items/README.md) | 1 | 1/323 | 30% | 0.093% |

### Scar Golem

- Combat lv **82**, HP **1,250**, tốc độ đánh 3.2s, damage type Normal, element Earth
- Max hit: Melee/Crush: 457
- Armour 110, Ward 0, Power rating 2,350, Protection rating 615
- Skill levels: Hitpoints 125, Attack 95, Strength 97, Defence 82, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,200, Crush Attack Bonus: 159, Melee Strength Bonus: 190, Stab Defence Bonus: 243, Slash Defence Bonus: 98, Block Defence Bonus: 301, Crush Defence Bonus: 214, Accurate Defence Bonus: 98, Powerful Defence Bonus: 214, Long-Range Defence Bonus: 156, Empowered Defence Bonus: 80, Focused Defence Bonus: 178, Armour: 110, Power rating (Normal Damage): 2,350, Protection rating (Normal Damage): 615
- Nơi xuất hiện: [Moonscarred Crater](areas.md#moonscarred-crater) (area), [Blighted Scar](dungeons.md#blighted-scar) (dungeon)
- Special attacks:
  - [Crushing Slam](attacks.md#crushing-slam) (25% mỗi lượt): 2× 100% normal damage (cách 600ms); on-hit: 50% Staggered (2 lượt) → mục tiêu
- Tiền rơi: 170–655 Gold Pieces
- Guaranteed drops: 1× [Blessed Iron Core](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Molten Glass](../items/README.md) | 20–40 | 30/81 | 30% | 11.111% |
| [Meteorite Ore](../items/README.md) | 15–30 | 20/81 | 30% | 7.407% |
| [Uncut Diamond](../items/README.md) | 10–20 | 20/81 | 30% | 7.407% |
| [Resonating Scarstone](../items/README.md) | 300–600 | 10/81 | 30% | 3.704% |
| [Golden Stardust](../items/README.md) | 10 | 1/81 | 30% | 0.37% |

### Elder Wyvern

- Combat lv **83**, HP **1,400**, tốc độ đánh 2.9s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 495
- Armour 0, Ward 0, Power rating 2,357, Protection rating 659
- Skill levels: Hitpoints 140, Attack 96, Strength 96, Defence 83, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 2,900, Stab Defence Bonus: 488, Slash Defence Bonus: 206, Crush Attack Bonus: 160, Crush Defence Bonus: 431, Block Defence Bonus: 600, Accurate Defence Bonus: 206, Powerful Defence Bonus: 431, Long-Range Defence Bonus: 319, Empowered Defence Bonus: 175, Focused Defence Bonus: 368, Melee Strength Bonus: 214, Power rating (Normal Damage): 2,357, Protection rating (Normal Damage): 659
- Nơi xuất hiện: [Gemstone Pinnacles](areas.md#gemstone-pinnacles) (area)
- Special attacks:
  - [Brutal Slam](attacks.md#brutal-slam) (25% mỗi lượt): 100% max hit; on-hit: 30% Staggered (2 lượt) → mục tiêu
- Passives:
  - **Wyvern**: 5% gây Staggered (2 lượt) lên đối thủ (khi đánh trúng); gây Guarded (1 lượt) lên bản thân (khi bị đánh trúng)
- Tiền rơi: 189–730 Gold Pieces
- Guaranteed drops: 1× [Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Wyvern Horn](../items/README.md) | 6–12 | 10/27 | 20% | 7.407% |
| [Gold Ruby Amulet](../items/README.md) | 1 | 10/27 | 20% | 7.407% |
| [Scorched Powder](../items/README.md) | 500–1,000 | 5/27 | 20% | 3.704% |
| [Dragonite Bar](../items/README.md) | 1–10 | 1/27 | 20% | 0.741% |
| [Dragon Mallet](../items/README.md) | 1 | 1/27 | 20% | 0.741% |

### Eraxi, the Blighted Scar

- Combat lv **83**, HP **3,600**, tốc độ đánh 2.7s, damage type Normal, element Earth
- Max hit: Melee/Slash: 466
- Armour 60, Ward 16, Power rating 2,375, Protection rating 1,020
- Skill levels: Hitpoints 360, Attack 97, Strength 97, Defence 83, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,700, Slash Attack Bonus: 201, Melee Strength Bonus: 195, Stab Defence Bonus: 116, Slash Defence Bonus: 250, Block Defence Bonus: 263, Crush Defence Bonus: 283, Accurate Defence Bonus: 297, Powerful Defence Bonus: 183, Long-Range Defence Bonus: 350, Empowered Defence Bonus: 209, Focused Defence Bonus: 95, Armour: 60, Maximum Ward: 16, Power rating (Normal Damage): 2,375, Protection rating (Normal Damage): 1,020
- Nơi xuất hiện: [Blighted Scar](dungeons.md#blighted-scar) (dungeon)
- Special attacks:
  - [Moon Ray](attacks.md#moon-ray) (25% mỗi lượt): 3× 40% normal damage (cách 450ms); on-hit: 10% Slowed (2 lượt) → mục tiêu, 5% Starblight → mục tiêu
  - [Starslash](attacks.md#starslash) (25% mỗi lượt): 100% normal damage; 0% normal damage (cách 1800ms); 3× 70% normal damage (cách 150ms)
  - [Meteor Shower](attacks.md#meteor-shower) (10% mỗi lượt): 4× 37.5% normal damage (cách 400ms); on-hit: 15% Stun (2 lượt) → mục tiêu, 15% Starblight → mục tiêu
- Passives:
  - **Starblighted**: 10% gây Starblight (1 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Qazarak, the Shiftsand Guardian

- Combat lv **83**, HP **2,750**, tốc độ đánh 2.8s, damage type Normal, element Earth
- Max hit: Magic/Empowered: 488
- Armour 0, Ward 20, Power rating 2,377, Protection rating 1,008
- Skill levels: Hitpoints 275, Attack 1, Strength 1, Defence 82, Ranged 1, Magic 130
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 626, Slash Defence Bonus: 562, Crush Defence Bonus: 626, Block Defence Bonus: 690, Accurate Defence Bonus: 175, Powerful Defence Bonus: 239, Long-Range Defence Bonus: 188, Empowered Attack Bonus: 288, Empowered Defence Bonus: 622, Focused Defence Bonus: 702, Maximum Ward: 20, Spell Max Hit: 295, Power rating (Normal Damage): 2,377, Protection rating (Normal Damage): 1,008
- Nơi xuất hiện: [Shiftsand Ruins](dungeons.md#shiftsand-ruins) (dungeon)
- Special attacks:
  - [Sand Burial](attacks.md#sand-burial) (25% mỗi lượt): 2× 63% normal damage (cách 750ms); on-hit: 15% Quicksand → mục tiêu
  - [Sand Wall](attacks.md#sand-wall) (10% mỗi lượt): 100% normal damage; pre-hit: Guarded (3 lượt) → bản thân, Evasive (3 lượt) → bản thân
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Shiftsand Guardian Sentinel

- Combat lv **83**, HP **960**, tốc độ đánh 2.8s, damage type Normal, element Earth
- Max hit: Magic/Focused: 455
- Armour 0, Ward 15, Power rating 2,377, Protection rating 508
- Skill levels: Hitpoints 96, Attack 1, Strength 1, Defence 82, Ranged 1, Magic 130
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 375, Slash Defence Bonus: 419, Crush Defence Bonus: 200, Block Defence Bonus: 419, Accurate Defence Bonus: 113, Powerful Defence Bonus: 69, Long-Range Defence Bonus: 156, Empowered Defence Bonus: 360, Focused Attack Bonus: 192, Focused Defence Bonus: 414, Maximum Ward: 15, Spell Max Hit: 275, Power rating (Normal Damage): 2,377, Protection rating (Normal Damage): 508
- Nơi xuất hiện: [Shiftsand Ruins](dungeons.md#shiftsand-ruins) (dungeon)
- Special attacks:
  - [Sand Waves](attacks.md#sand-waves) (25% mỗi lượt): 4× 52% normal damage (cách 600ms); on-hit: 5% Quicksand → mục tiêu
  - [Sand Wall](attacks.md#sand-wall) (10% mỗi lượt): 100% normal damage; pre-hit: Guarded (3 lượt) → bản thân, Evasive (3 lượt) → bản thân
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Tornadic Elemental

- Combat lv **83**, HP **1,400**, tốc độ đánh 2.4s, damage type Normal, element Air
- Max hit: Magic/Empowered: 504
- Armour 0, Ward 0, Power rating 2,370, Protection rating 659
- Skill levels: Hitpoints 140, Attack 1, Strength 1, Defence 83, Ranged 1, Magic 129
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,400, Empowered Attack Bonus: 230, Stab Defence Bonus: 816, Slash Defence Bonus: 733, Block Defence Bonus: 900, Crush Defence Bonus: 816, Accurate Defence Bonus: 86, Powerful Defence Bonus: 120, Long-Range Defence Bonus: 93, Empowered Defence Bonus: 649, Focused Defence Bonus: 733, Spell Max Hit: 306, Power rating (Normal Damage): 2,370, Protection rating (Normal Damage): 659
- Nơi xuất hiện: [Windy Plains](areas.md#windy-plains) (area)
- Special attacks:
  - [Tornado](attacks.md#tornado) (25% mỗi lượt): 8× 50% normal damage (cách 500ms)
- Passives:
  - **Windmaker**: 25% gây Haste (2 lượt) lên bản thân (khi bị đánh trúng); 25% gây Slowed (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 208–928 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Air Rune](../items/README.md) | 6–10 | 350/881 | 100% | 39.728% |
| [Decay Rune](../items/README.md) | 4–8 | 300/881 | 100% | 34.052% |
| [Glitter Dust](../items/README.md) | 30–50 | 200/881 | 100% | 22.701% |
| [Elemental Wizard Hat](../items/README.md) | 1 | 30/881 | 100% | 3.405% |
| [Tornadic Staff](../items/README.md) | 1 | 1/881 | 100% | 0.114% |

### Black Dragon

- Combat lv **85**, HP **1,480**, tốc độ đánh 2.9s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 504
- Armour 0, Ward 0, Power rating 2,412, Protection rating 712
- Skill levels: Hitpoints 148, Attack 1, Strength 1, Defence 85, Ranged 131, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,900, Stab Defence Bonus: 189, Slash Defence Bonus: 212, Crush Defence Bonus: 212, Block Defence Bonus: 269, Accurate Defence Bonus: 384, Powerful Attack Bonus: 283, Powerful Defence Bonus: 442, Long-Range Defence Bonus: 327, Empowered Defence Bonus: 972, Focused Defence Bonus: 1,071, Ranged Strength Bonus: 152, Power rating (Normal Damage): 2,412, Protection rating (Normal Damage): 712
- Nơi xuất hiện: [Gemstone Pinnacles](areas.md#gemstone-pinnacles) (area), [Black Dragon's Lair](dungeons.md#black-dragon-s-lair) (dungeon)
- Special attacks:
  - [Dragonbreath](attacks.md#dragonbreath) (25% mỗi lượt): 15× 25% normal damage (cách 150ms); on-hit: 50% Burn → mục tiêu
- Passives:
  - **Black Dragon**: +100% chance to ignore Burn; 25% gây Scorch lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 200–770 Gold Pieces
- Guaranteed drops: 1× [Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Black Dragonhide](../items/README.md) | 6–12 | 10/24 | 100% | 41.667% |
| [Charcoal](../items/README.md) | 3–5 | 6/24 | 100% | 25% |
| [Scorched Powder](../items/README.md) | 30–60 | 6/24 | 100% | 25% |
| [Dragonite Bar](../items/README.md) | 1–6 | 1/24 | 100% | 4.167% |
| [Small Black Dragonscale](../items/README.md) | 1–4 | 1/24 | 100% | 4.167% |

### Flamberian Defector

- Combat lv **85**, HP **13,000**, tốc độ đánh 2.8s, damage type Normal, element Fire
- Max hit: Ranged/Accurate: 521
- Armour 0, Ward 0, Power rating 2,425, Protection rating 1,044
- Skill levels: Hitpoints 1300, Attack 1, Strength 1, Defence 85, Ranged 132, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,800, Accurate Attack Bonus: 391, Ranged Strength Bonus: 158, Stab Defence Bonus: 1,013, Slash Defence Bonus: 300, Block Defence Bonus: 964, Crush Defence Bonus: 1,013, Accurate Defence Bonus: 1,160, Powerful Defence Bonus: 1,062, Long-Range Defence Bonus: 1,258, Empowered Defence Bonus: 1,204, Focused Defence Bonus: 1,190, Power rating (Normal Damage): 2,425, Protection rating (Normal Damage): 1,044
- Nơi xuất hiện: –
- Special attacks:
  - [Flame Barrage](attacks.md#flame-barrage) (35% mỗi lượt): 5× 60% normal damage (cách 250ms); on-hit: 50% Burn → mục tiêu
  - [Scouting](attacks.md#scouting) (25% mỗi lượt): 0% normal damage; pre-hit: Scouting (2 lượt) → bản thân
  - [Burning Shield](attacks.md#burning-shield) (15% mỗi lượt): 0% normal damage; pre-hit: Burning Shield (4 lượt) → bản thân; on-hit: 25% Burn → mục tiêu
- Passives:
  - **Inner Flame**: gây Burning Flame (1 stack) lên đối thủ (khi đánh trúng); 50% gây Burn lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Wind Ripper Drake

- Combat lv **85**, HP **1,530**, tốc độ đánh 2.3s, damage type Normal, element Air
- Max hit: Ranged/Accurate: 481
- Armour 0, Ward 0, Power rating 2,412, Protection rating 749
- Skill levels: Hitpoints 153, Attack 1, Strength 1, Defence 85, Ranged 131, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,300, Accurate Attack Bonus: 283, Ranged Strength Bonus: 142, Stab Defence Bonus: 407, Slash Defence Bonus: 237, Block Defence Bonus: 322, Crush Defence Bonus: 407, Accurate Defence Bonus: 265, Powerful Defence Bonus: 61, Long-Range Defence Bonus: 336, Empowered Defence Bonus: 918, Focused Defence Bonus: 833, Power rating (Normal Damage): 2,412, Protection rating (Normal Damage): 749
- Nơi xuất hiện: [Windy Plains](areas.md#windy-plains) (area)
- Special attacks:
  - [Wind Ripper](attacks.md#wind-ripper) (25% mỗi lượt): 3× 55% normal damage (cách 300ms); on-hit: Exposed (2 lượt) → mục tiêu
  - [Wind Drifter](attacks.md#wind-drifter) (10% mỗi lượt): 0% normal damage; pre-hit: Guarded → bản thân, Evasive (2 lượt) → bản thân
- Passives:
  - **Windmaker**: 25% gây Haste (2 lượt) lên bản thân (khi bị đánh trúng); 25% gây Slowed (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 227–1,012 Gold Pieces
- Guaranteed drops: 1× [Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Dragon Bone Arrow](../items/README.md) | 10–15 | 200/545 | 100% | 36.697% |
| [Glitter Dust](../items/README.md) | 35–60 | 200/545 | 100% | 36.697% |
| [Dragon Arrows](../items/README.md) | 10–15 | 100/545 | 100% | 18.349% |
| [Spectre Arrows](../items/README.md) | 10–15 | 25/545 | 100% | 4.587% |
| [Wind Ripper Scale](../items/README.md) | 1 | 20/545 | 100% | 3.67% |

### Blood Imp

- Combat lv **86**, HP **1,480**, tốc độ đánh 2.4s, damage type Normal, element Air
- Max hit: Melee/Stab: 398
- Armour 0, Ward 0, Power rating 2,439, Protection rating 728
- Skill levels: Hitpoints 148, Attack 100, Strength 98, Defence 87, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Attack Bonus: 177, Stab Defence Bonus: 450, Slash Defence Bonus: 496, Crush Defence Bonus: 274, Block Defence Bonus: 216, Accurate Defence Bonus: 333, Powerful Defence Bonus: 567, Long-Range Defence Bonus: 508, Empowered Defence Bonus: 384, Focused Defence Bonus: 183, Melee Strength Bonus: 155, Lifesteal: 0.1, Power rating (Normal Damage): 2,439, Protection rating (Normal Damage): 728
- Nơi xuất hiện: [Bloodlands](areas.md#bloodlands) (area), [Blood Sanctum](dungeons.md#blood-sanctum) (dungeon)
- Special attacks:
  - [Hemorrhage](attacks.md#hemorrhage) (25% mỗi lượt): 125% normal damage; on-hit: 30% Bleed → mục tiêu
- Passives:
  - **Blood Circulation**: +75% chance to ignore Bleed; 25% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: 196–755 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blood Catalyst](../items/README.md) | 15–20 | 400/451 | 60% | 53.215% |
| [Rune Dagger](../items/README.md) | 1–15 | 30/451 | 60% | 3.991% |
| [Dragon Dagger](../items/README.md) | 1–15 | 20/451 | 60% | 2.661% |
| [Blood Sapping Dagger](../items/README.md) | 1 | 1/451 | 60% | 0.133% |

### Sapphire Dragon

- Combat lv **86**, HP **1,550**, tốc độ đánh 2.9s, damage type Normal, element Fire
- Max hit: Magic/Focused: 509
- Armour 0, Ward 0, Power rating 2,446, Protection rating 757
- Skill levels: Hitpoints 155, Attack 1, Strength 1, Defence 86, Ranged 1, Magic 133
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,900, Stab Defence Bonus: 506, Slash Defence Bonus: 564, Crush Defence Bonus: 273, Block Defence Bonus: 564, Accurate Defence Bonus: 156, Powerful Defence Bonus: 98, Long-Range Defence Bonus: 215, Empowered Defence Bonus: 487, Focused Attack Bonus: 237, Focused Defence Bonus: 560, Spell Max Hit: 305, Power rating (Normal Damage): 2,446, Protection rating (Normal Damage): 757
- Nơi xuất hiện: [Gemstone Pinnacles](areas.md#gemstone-pinnacles) (area)
- Special attacks:
  - [Dragonbreath](attacks.md#dragonbreath) (25% mỗi lượt): 15× 25% normal damage (cách 150ms); on-hit: 50% Burn → mục tiêu
- Passives:
  - **Gemscales**: +100% chance to ignore Burn
- Tiền rơi: 209–805 Gold Pieces
- Guaranteed drops: 1× [Large Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Uncut Sapphire](../items/README.md) | 15–25 | 200/265 | 25% | 18.868% |
| [Dragonite Bar](../items/README.md) | 4–8 | 50/265 | 25% | 4.717% |
| [Scorched Powder](../items/README.md) | 500–1,000 | 12/265 | 25% | 1.132% |
| [Elemental Wizard Bottoms](../items/README.md) | 1 | 2/265 | 25% | 0.189% |
| [Sapphire Gemscale](../items/README.md) | 1 | 1/265 | 25% | 0.094% |

### Ruby Dragon

- Combat lv **87**, HP **1,650**, tốc độ đánh 2.9s, damage type Normal, element Fire
- Max hit: Melee/Crush: 509
- Armour 0, Ward 0, Power rating 2,467, Protection rating 804
- Skill levels: Hitpoints 165, Attack 101, Strength 100, Defence 87, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 2,900, Stab Defence Bonus: 511, Slash Defence Bonus: 217, Crush Attack Bonus: 166, Crush Defence Bonus: 452, Block Defence Bonus: 629, Accurate Defence Bonus: 217, Powerful Defence Bonus: 452, Long-Range Defence Bonus: 334, Empowered Defence Bonus: 184, Focused Defence Bonus: 387, Melee Strength Bonus: 212, Power rating (Normal Damage): 2,467, Protection rating (Normal Damage): 804
- Nơi xuất hiện: [Gemstone Pinnacles](areas.md#gemstone-pinnacles) (area)
- Special attacks:
  - [Dragonbreath](attacks.md#dragonbreath) (25% mỗi lượt): 15× 25% normal damage (cách 150ms); on-hit: 50% Burn → mục tiêu
- Passives:
  - **Gemscales**: +100% chance to ignore Burn
- Tiền rơi: 222–855 Gold Pieces
- Guaranteed drops: 1× [Large Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Uncut Ruby](../items/README.md) | 15–25 | 200/265 | 25% | 18.868% |
| [Dragonite Bar](../items/README.md) | 4–8 | 50/265 | 25% | 4.717% |
| [Scorched Powder](../items/README.md) | 750–1,500 | 12/265 | 25% | 1.132% |
| [Dragon Platelegs](../items/README.md) | 1 | 2/265 | 25% | 0.189% |
| [Ruby Gemscale](../items/README.md) | 1 | 1/265 | 25% | 0.094% |

### Blood Hound

- Combat lv **88**, HP **1,700**, tốc độ đánh 2.6s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 486
- Armour 0, Ward 0, Power rating 2,501, Protection rating 813
- Skill levels: Hitpoints 170, Attack 102, Strength 102, Defence 88, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 220, Slash Attack Bonus: 169, Slash Defence Bonus: 458, Crush Defence Bonus: 517, Block Defence Bonus: 482, Accurate Defence Bonus: 541, Powerful Defence Bonus: 339, Long-Range Defence Bonus: 637, Empowered Defence Bonus: 392, Focused Defence Bonus: 187, Melee Strength Bonus: 195, Lifesteal: 0.1, Power rating (Normal Damage): 2,501, Protection rating (Normal Damage): 813
- Nơi xuất hiện: [Bloodlands](areas.md#bloodlands) (area)
- Special attacks:
  - [Maul](attacks.md#maul) (25% mỗi lượt): 2× 65% normal damage (cách 500ms); pre-hit: Scent of Blood → bản thân; on-hit: 40% Bleed → mục tiêu
- Passives:
  - **Blood Circulation**: +75% chance to ignore Bleed; 25% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: 219–845 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blood Catalyst](../items/README.md) | 20–35 | 400/562 | 60% | 42.705% |
| [Rune Boots](../items/README.md) | 1–15 | 100/562 | 60% | 10.676% |
| [Dragon Boots](../items/README.md) | 1–15 | 60/562 | 60% | 6.406% |
| [Scent of Blood Ring](../items/README.md) | 1 | 1/562 | 60% | 0.107% |
| [Blood Boots](../items/README.md) | 1 | 1/562 | 60% | 0.107% |

### Emerald Dragon

- Combat lv **88**, HP **1,750**, tốc độ đánh 2.9s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 516
- Armour 0, Ward 0, Power rating 2,501, Protection rating 851
- Skill levels: Hitpoints 175, Attack 1, Strength 1, Defence 88, Ranged 136, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,900, Stab Defence Bonus: 196, Slash Defence Bonus: 220, Crush Defence Bonus: 220, Block Defence Bonus: 279, Accurate Defence Bonus: 398, Powerful Attack Bonus: 292, Powerful Defence Bonus: 458, Long-Range Defence Bonus: 339, Empowered Defence Bonus: 1,007, Focused Defence Bonus: 1,109, Ranged Strength Bonus: 150, Power rating (Normal Damage): 2,501, Protection rating (Normal Damage): 851
- Nơi xuất hiện: [Gemstone Pinnacles](areas.md#gemstone-pinnacles) (area)
- Special attacks:
  - [Dragonbreath](attacks.md#dragonbreath) (25% mỗi lượt): 15× 25% normal damage (cách 150ms); on-hit: 50% Burn → mục tiêu
- Passives:
  - **Gemscales**: +100% chance to ignore Burn
- Tiền rơi: 235–905 Gold Pieces
- Guaranteed drops: 1× [Large Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Uncut Emerald](../items/README.md) | 10–20 | 200/265 | 25% | 18.868% |
| [Dragonite Bar](../items/README.md) | 4–8 | 50/265 | 25% | 4.717% |
| [Scorched Powder](../items/README.md) | 800–1,700 | 12/265 | 25% | 1.132% |
| [Caribou Leather Chaps](../items/README.md) | 1 | 2/265 | 25% | 0.189% |
| [Emerald Gemscale](../items/README.md) | 1 | 1/265 | 25% | 0.094% |

### Blood Reaper

- Combat lv **89**, HP **1,950**, tốc độ đánh 2.7s, damage type Normal, element Water
- Max hit: Melee/Slash: 513
- Armour 0, Ward 0, Power rating 2,544, Protection rating 900
- Skill levels: Hitpoints 195, Attack 104, Strength 104, Defence 89, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Defence Bonus: 223, Slash Attack Bonus: 171, Slash Defence Bonus: 465, Crush Defence Bonus: 525, Block Defence Bonus: 489, Accurate Defence Bonus: 549, Powerful Defence Bonus: 344, Long-Range Defence Bonus: 646, Empowered Defence Bonus: 397, Focused Defence Bonus: 189, Melee Strength Bonus: 205, Lifesteal: 0.1, Power rating (Normal Damage): 2,544, Protection rating (Normal Damage): 900
- Nơi xuất hiện: [Bloodlands](areas.md#bloodlands) (area)
- Special attacks:
  - [Blood Reap](attacks.md#blood-reap) (25% mỗi lượt): 5× 30% normal damage (cách 500ms); on-hit: 50% Bleed → mục tiêu
- Passives:
  - **Blood Circulation**: +75% chance to ignore Bleed; 25% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: 244–940 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blood Catalyst](../items/README.md) | 35–50 | 400/571 | 50% | 35.026% |
| [Rune 2H Sword](../items/README.md) | 1–10 | 90/571 | 50% | 7.881% |
| [Dragonite Bar](../items/README.md) | 3–5 | 50/571 | 50% | 4.378% |
| [Dragon 2H Sword](../items/README.md) | 1–10 | 30/571 | 50% | 2.627% |
| [Blood Reap Scythe](../items/README.md) | 1 | 1/571 | 50% | 0.088% |

### Drowned Crewman

- Combat lv **89**, HP **1,570**, tốc độ đánh 2.6s, damage type Normal, element Water
- Max hit: Melee/Slash: 523
- Armour 0, Ward 0, Power rating 2,531, Protection rating 801
- Skill levels: Hitpoints 157, Attack 103, Strength 102, Defence 91, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 171, Slash Attack Bonus: 144, Slash Defence Bonus: 360, Crush Defence Bonus: 408, Block Defence Bonus: 379, Accurate Defence Bonus: 427, Powerful Defence Bonus: 266, Long-Range Defence Bonus: 502, Empowered Defence Bonus: 306, Focused Defence Bonus: 144, Melee Strength Bonus: 215, Power rating (Normal Damage): 2,531, Protection rating (Normal Damage): 801
- Nơi xuất hiện: [Shipwreck Isles](areas.md#shipwreck-isles) (area)
- Special attacks:
  - [Wild Slam](attacks.md#wild-slam) (30% mỗi lượt): 100% max hit
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: 212–815 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Gold Sapphire Ring](../items/README.md) | 1–15 | 100/231 | 20% | 8.658% |
| [Silver Diamond Ring](../items/README.md) | 1–15 | 80/231 | 20% | 6.926% |
| [Gold Diamond Ring](../items/README.md) | 1–15 | 50/231 | 20% | 4.329% |
| [Hivemind Hat](../items/README.md) | 1 | 1/231 | 20% | 0.087% |

### Shambling Beast - Phase 1

- Combat lv **89**, HP **14,000**, tốc độ đánh 3.6s, damage type Normal, element Earth
- Max hit: Melee/Crush: 781
- Armour 0, Ward 0, Power rating 2,535, Protection rating 1,093
- Skill levels: Hitpoints 1400, Attack 104, Strength 103, Defence 89, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,600, Crush Attack Bonus: 353, Melee Strength Bonus: 350, Stab Defence Bonus: 846, Slash Defence Bonus: 673, Block Defence Bonus: 916, Crush Defence Bonus: 812, Accurate Defence Bonus: 673, Powerful Defence Bonus: 812, Long-Range Defence Bonus: 743, Empowered Defence Bonus: 482, Focused Defence Bonus: 770, Power rating (Normal Damage): 2,535, Protection rating (Normal Damage): 1,093
- Nơi xuất hiện: –
- Special attacks:
  - [Shambling Whips](attacks.md#shambling-whips) (70% mỗi lượt): 4× 70% normal damage (cách 500ms); on-hit: 30% Sting → mục tiêu, 30% Poison → mục tiêu, 30% Bleed → mục tiêu
  - [Pestilence](attacks.md#pestilence) (20% mỗi lượt): 100% max hit; pre-hit: Pestilent (2 lượt) → mục tiêu; on-hit: 75% Poison → mục tiêu
  - [Shambling Protection](attacks.md#shambling-protection) (10% mỗi lượt): 0% normal damage; pre-hit: Shambling Protection (4 lượt) → bản thân
- Passives:
  - **Acid Shambler**: +1% Poison lifesteal; +75% chance to ignore Sting; +75% chance to ignore Poison; gây Acid Burn lên đối thủ (khi đánh trúng); 15% gây Acid Burns lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Shambling Beast - Phase 2

- Combat lv **89**, HP **14,000**, tốc độ đánh 3.3s, damage type Normal, element Earth
- Max hit: Ranged/Long-Range: 862
- Armour 0, Ward 0, Power rating 2,535, Protection rating 1,093
- Skill levels: Hitpoints 1400, Attack 1, Strength 1, Defence 89, Ranged 138, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 3,300, Long-Range Attack Bonus: 611, Ranged Strength Bonus: 290, Stab Defence Bonus: 117, Slash Defence Bonus: 321, Block Defence Bonus: 339, Crush Defence Bonus: 339, Accurate Defence Bonus: 392, Powerful Defence Bonus: 446, Long-Range Defence Bonus: 410, Empowered Defence Bonus: 426, Focused Defence Bonus: 421, Power rating (Normal Damage): 2,535, Protection rating (Normal Damage): 1,093
- Nơi xuất hiện: –
- Special attacks:
  - [Bile Breath](attacks.md#bile-breath) (30% mỗi lượt): 0% normal damage (cách 1200ms); 6× 60% normal damage (cách 250ms); on-hit: 30% Stun (1 lượt) → mục tiêu, 50% Poison → mục tiêu
  - [Toxic Volley](attacks.md#toxic-volley) (50% mỗi lượt): 4× 75% normal damage (cách 450ms); on-hit: 75% Poison → mục tiêu, 50% Slowed (2 lượt) → mục tiêu
  - [Writhe](attacks.md#writhe) (20% mỗi lượt): 100% max hit; pre-hit: Poison Weak (4 lượt) → mục tiêu, Pestilent (4 lượt) → mục tiêu; on-hit: Poison → mục tiêu
- Passives:
  - **Acid Shambler**: +1% Poison lifesteal; +75% chance to ignore Sting; +75% chance to ignore Poison; gây Acid Burn lên đối thủ (khi đánh trúng); 15% gây Acid Burns lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Blood Fiend

- Combat lv **90**, HP **1,950**, tốc độ đánh 2.7s, damage type Normal, element Neutral
- Max hit: Ranged/Accurate: 514
- Armour 0, Ward 0, Power rating 2,549, Protection rating 900
- Skill levels: Hitpoints 195, Attack 1, Strength 1, Defence 89, Ranged 139, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Defence Bonus: 284, Slash Defence Bonus: 163, Crush Defence Bonus: 284, Block Defence Bonus: 223, Accurate Attack Bonus: 297, Accurate Defence Bonus: 465, Powerful Defence Bonus: 344, Long-Range Defence Bonus: 586, Empowered Defence Bonus: 1,126, Focused Defence Bonus: 1,022, Ranged Strength Bonus: 145, Lifesteal: 0.1, Power rating (Normal Damage): 2,549, Protection rating (Normal Damage): 900
- Nơi xuất hiện: [Bloodlands](areas.md#bloodlands) (area), [Blood Sanctum](dungeons.md#blood-sanctum) (dungeon)
- Special attacks:
  - [Blood Volley](attacks.md#blood-volley) (25% mỗi lượt): 3× 55% normal damage (cách 600ms); on-hit: 50% Bleed → mục tiêu
- Passives:
  - **Blood Circulation**: +75% chance to ignore Bleed; 25% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: 244–940 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blood Catalyst](../items/README.md) | 35–50 | 400/571 | 50% | 35.026% |
| [Rune Arrows](../items/README.md) | 35–70 | 90/571 | 50% | 7.881% |
| [Dragon Arrows](../items/README.md) | 35–70 | 50/571 | 50% | 4.378% |
| [Redwood Bow](../items/README.md) | 1–40 | 30/571 | 50% | 2.627% |
| [Blood Volley Bow](../items/README.md) | 1 | 1/571 | 50% | 0.088% |

### Blood Summoner

- Combat lv **90**, HP **1,950**, tốc độ đánh 2.7s, damage type Normal, element Water
- Max hit: Magic/Focused: 518
- Armour 0, Ward 0, Power rating 2,549, Protection rating 900
- Skill levels: Hitpoints 195, Attack 1, Strength 1, Defence 89, Ranged 1, Magic 139
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Defence Bonus: 525, Slash Defence Bonus: 586, Crush Defence Bonus: 284, Block Defence Bonus: 586, Accurate Defence Bonus: 163, Powerful Defence Bonus: 102, Long-Range Defence Bonus: 223, Empowered Defence Bonus: 506, Focused Attack Bonus: 247, Focused Defence Bonus: 581, Lifesteal: 0.1, Spell Max Hit: 305, Power rating (Normal Damage): 2,549, Protection rating (Normal Damage): 900
- Nơi xuất hiện: [Bloodlands](areas.md#bloodlands) (area), [Blood Sanctum](dungeons.md#blood-sanctum) (dungeon)
- Special attacks:
  - [Blood Spikes](attacks.md#blood-spikes) (25% mỗi lượt): 4× 45% normal damage (cách 400ms); on-hit: 50% Bleed → mục tiêu
- Passives:
  - **Blood Circulation**: +75% chance to ignore Bleed; 25% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: 244–940 Gold Pieces
- Guaranteed drops: –

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Blood Catalyst](../items/README.md) | 35–50 | 400/571 | 50% | 35.026% |
| [Blood Rune](../items/README.md) | 100–200 | 90/571 | 50% | 7.881% |
| [Decay Rune](../items/README.md) | 100–200 | 50/571 | 50% | 4.378% |
| [Water Fury Staff](../items/README.md) | 1–10 | 30/571 | 50% | 2.627% |
| [Blood Spikes Staff](../items/README.md) | 1 | 1/571 | 50% | 0.088% |

### Drowned Rifleman

- Combat lv **90**, HP **1,620**, tốc độ đánh 2.9s, damage type Normal, element Water
- Max hit: Ranged/Long-Range: 535
- Armour 0, Ward 0, Power rating 2,556, Protection rating 850
- Skill levels: Hitpoints 162, Attack 1, Strength 1, Defence 92, Ranged 138, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,900, Stab Defence Bonus: 154, Slash Defence Bonus: 125, Crush Defence Bonus: 173, Block Defence Bonus: 173, Accurate Defence Bonus: 316, Powerful Defence Bonus: 460, Long-Range Attack Bonus: 250, Long-Range Defence Bonus: 364, Empowered Defence Bonus: 883, Focused Defence Bonus: 801, Ranged Strength Bonus: 155, Power rating (Normal Damage): 2,556, Protection rating (Normal Damage): 850
- Nơi xuất hiện: [Shipwreck Isles](areas.md#shipwreck-isles) (area)
- Special attacks:
  - [Wild Shots](attacks.md#wild-shots) (30% mỗi lượt): 4× 75% normal damage (cách 300ms)
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: 218–840 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Hard Elk Leather Vambraces](../items/README.md) | 1–15 | 100/226 | 20% | 8.85% |
| [Studded Elk Leather Vambraces](../items/README.md) | 1–15 | 80/226 | 20% | 7.08% |
| [Dragon 2H Crossbow](../items/README.md) | 1–5 | 25/226 | 20% | 2.212% |
| [Diamond Bolts](../items/README.md) | 75–150 | 20/226 | 20% | 1.77% |
| [Drowned Vambraces](../items/README.md) | 1 | 1/226 | 20% | 0.088% |

### King Black Dragon

- Combat lv **90**, HP **6,600**, tốc độ đánh 3s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 515
- Armour 0, Ward 0, Power rating 2,555, Protection rating 1,081
- Skill levels: Hitpoints 660, Attack 1, Strength 1, Defence 88, Ranged 140, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 3,000, Stab Defence Bonus: 230, Slash Defence Bonus: 258, Crush Defence Bonus: 258, Block Defence Bonus: 327, Accurate Defence Bonus: 465, Powerful Attack Bonus: 372, Powerful Defence Bonus: 534, Long-Range Defence Bonus: 396, Empowered Defence Bonus: 1,174, Focused Defence Bonus: 1,293, Ranged Strength Bonus: 144, Power rating (Normal Damage): 2,555, Protection rating (Normal Damage): 1,081
- Nơi xuất hiện: [Black Dragon's Lair](dungeons.md#black-dragon-s-lair) (dungeon)
- Special attacks:
  - [Heavy Dragon Breath](attacks.md#heavy-dragon-breath) (10% mỗi lượt): 15× 30% normal damage (cách 150ms); on-hit: 80% Burn → mục tiêu
  - [Fireball](attacks.md#fireball) (25% mỗi lượt): 100% max hit; on-hit: 50% Burn → mục tiêu
- Passives:
  - **Black Dragon**: +100% chance to ignore Burn; 25% gây Scorch lên đối thủ (khi bị đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Tri Horned Kracken

- Combat lv **90**, HP **17,000**, tốc độ đánh 4s, damage type Normal, element Water
- Max hit: Melee/Stab: 378
- Armour 0, Ward 0, Power rating 2,569, Protection rating 1,105
- Skill levels: Hitpoints 1700, Attack 105, Strength 105, Defence 90, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 4,000, Stab Attack Bonus: 255, Melee Strength Bonus: 132, Stab Defence Bonus: 1,229, Slash Defence Bonus: 1,270, Block Defence Bonus: 1,021, Crush Defence Bonus: 585, Accurate Defence Bonus: 1,125, Powerful Defence Bonus: 763, Long-Range Defence Bonus: 1,281, Empowered Defence Bonus: 1,166, Focused Defence Bonus: 1,135, Power rating (Normal Damage): 2,569, Protection rating (Normal Damage): 1,105
- Nơi xuất hiện: –
- Special attacks:
  - [Slimy Smack](attacks.md#slimy-smack) (40% mỗi lượt): 130% normal damage; on-hit: 40% Stun (2 lượt) → mục tiêu
  - [Spearing Spine](attacks.md#spearing-spine) (25% mỗi lượt): 100% max hit; on-hit: 80% Bleed → mục tiêu
  - [Tri Horn Strke](attacks.md#tri-horn-strke) (15% mỗi lượt): 3× 100% normal damage (cách 400ms); on-hit: 50% Bleed → mục tiêu, 25% Deep Wound (1 stack) → mục tiêu
- Passives:
  - **Water Domain**: 40% gây Slowed (1 lượt) lên đối thủ (khi tấn công); 40% gây Haste lên bản thân (khi tấn công)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Drowned Possessor

- Combat lv **91**, HP **1,680**, tốc độ đánh 2.8s, damage type Normal, element Water
- Max hit: Magic/Empowered: 540
- Armour 0, Ward 0, Power rating 2,590, Protection rating 859
- Skill levels: Hitpoints 168, Attack 1, Strength 1, Defence 93, Ranged 1, Magic 140
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 465, Slash Defence Bonus: 417, Crush Defence Bonus: 465, Block Defence Bonus: 514, Accurate Defence Bonus: 127, Powerful Defence Bonus: 175, Long-Range Defence Bonus: 136, Empowered Attack Bonus: 210, Empowered Defence Bonus: 461, Focused Defence Bonus: 521, Spell Max Hit: 317, Power rating (Normal Damage): 2,590, Protection rating (Normal Damage): 859
- Nơi xuất hiện: [Shipwreck Isles](areas.md#shipwreck-isles) (area)
- Special attacks:
  - [Mind Drain](attacks.md#mind-drain) (30% mỗi lượt): 8× 40% normal damage (cách 300ms); on-hit: Mind Drain → mục tiêu
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: 226–870 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Water Wizard Robe](../items/README.md) | 1–5 | 120/251 | 20% | 9.562% |
| [Mud Wizard Robe](../items/README.md) | 1–5 | 80/251 | 20% | 6.375% |
| [Elemental Wizard Robe](../items/README.md) | 1–5 | 50/251 | 20% | 3.984% |
| [Mind Drain Medallion](../items/README.md) | 1 | 1/251 | 20% | 0.08% |

### Drowned Quartermaster

- Combat lv **91**, HP **1,680**, tốc độ đánh 2.6s, damage type Normal, element Water
- Max hit: Melee/Slash: 542
- Armour 0, Ward 0, Power rating 2,590, Protection rating 859
- Skill levels: Hitpoints 168, Attack 105, Strength 105, Defence 93, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 175, Slash Attack Bonus: 147, Slash Defence Bonus: 369, Crush Defence Bonus: 417, Block Defence Bonus: 388, Accurate Defence Bonus: 436, Powerful Defence Bonus: 272, Long-Range Defence Bonus: 514, Empowered Defence Bonus: 313, Focused Defence Bonus: 147, Melee Strength Bonus: 218, Power rating (Normal Damage): 2,590, Protection rating (Normal Damage): 859
- Nơi xuất hiện: [Shipwreck Isles](areas.md#shipwreck-isles) (area)
- Special attacks:
  - [Wild Strikes](attacks.md#wild-strikes) (30% mỗi lượt): 4× 75% normal damage (cách 400ms)
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: 226–870 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Dragon Boots](../items/README.md) | 1–4 | 70/211 | 20% | 6.635% |
| [Elemental Wizard Boots](../items/README.md) | 1–4 | 70/211 | 20% | 6.635% |
| [Caribou Leather Boots](../items/README.md) | 1–4 | 70/211 | 20% | 6.635% |
| [Drowned Boots](../items/README.md) | 1 | 1/211 | 20% | 0.095% |

### Sanguis, the Crimson Arcanist

- Combat lv **91**, HP **3,700**, tốc độ đánh 2.8s, damage type Normal, element Water
- Max hit: Magic/Focused: 470
- Armour 0, Ward 0, Power rating 2,583, Protection rating 1,105
- Skill levels: Hitpoints 370, Attack 1, Strength 1, Defence 90, Ranged 1, Magic 141
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 246, Slash Defence Bonus: 276, Crush Defence Bonus: 129, Block Defence Bonus: 276, Accurate Defence Bonus: 192, Powerful Defence Bonus: 122, Long-Range Defence Bonus: 262, Empowered Defence Bonus: 592, Focused Attack Bonus: 312, Focused Defence Bonus: 679, Lifesteal: 0.12, Spell Max Hit: 275, Power rating (Normal Damage): 2,583, Protection rating (Normal Damage): 1,105
- Nơi xuất hiện: [Blood Sanctum](dungeons.md#blood-sanctum) (dungeon)
- Special attacks:
  - [Sanguine Lashes](attacks.md#sanguine-lashes) (25% mỗi lượt): 2× 100% normal damage (cách 200ms); on-hit: 70% Bleed → mục tiêu
  - [Sanguine Vortex](attacks.md#sanguine-vortex) (25% mỗi lượt): 3× 42% normal damage (cách 400ms); on-hit: 25% Ensnared (2 lượt) → mục tiêu, 10% Bleed → mục tiêu
  - [Blood Frenzy](attacks.md#blood-frenzy) (10% mỗi lượt): 100% normal damage; pre-hit: Haste (2 lượt) → bản thân, Accurate (2 lượt) → bản thân
- Passives:
  - **Blood Circulation**: +75% chance to ignore Bleed; 25% gây Bleed lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Drowned Pirate Captain

- Combat lv **92**, HP **1,750**, tốc độ đánh 2.6s, damage type Normal, element Water
- Max hit: Melee/Block: 546
- Armour 0, Ward 0, Power rating 2,609, Protection rating 899
- Skill levels: Hitpoints 175, Attack 106, Strength 106, Defence 93, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 467, Slash Defence Bonus: 273, Crush Defence Bonus: 176, Block Attack Bonus: 158, Block Defence Bonus: 370, Accurate Defence Bonus: 418, Powerful Defence Bonus: 224, Long-Range Defence Bonus: 467, Empowered Defence Bonus: 148, Focused Defence Bonus: 315, Melee Strength Bonus: 218, Power rating (Normal Damage): 2,609, Protection rating (Normal Damage): 899
- Nơi xuất hiện: [Shipwreck Isles](areas.md#shipwreck-isles) (area)
- Special attacks:
  - [Drowned Control](attacks.md#drowned-control) (30% mỗi lượt): 4× 100% normal damage (cách 400ms)
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: 235–905 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Caribou Leather Cowl](../items/README.md) | 1–5 | 75/226 | 20% | 6.637% |
| [Dragon Helmet](../items/README.md) | 1–5 | 75/226 | 20% | 6.637% |
| [Elemental Wizard Hat](../items/README.md) | 1–5 | 75/226 | 20% | 6.637% |
| [Drowned Defender](../items/README.md) | 1 | 1/226 | 20% | 0.088% |

### Kelsarin Skirmisher

- Combat lv **92**, HP **1,480**, tốc độ đánh 2.4s, damage type Normal, element Earth
- Max hit: Ranged/Accurate: 590
- Armour 0, Ward 0, Power rating 2,631, Protection rating 778
- Skill levels: Hitpoints 148, Attack 1, Strength 1, Defence 93, Ranged 143, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Defence Bonus: 295, Slash Defence Bonus: 170, Crush Defence Bonus: 295, Block Defence Bonus: 232, Accurate Attack Bonus: 307, Accurate Defence Bonus: 483, Powerful Defence Bonus: 358, Long-Range Defence Bonus: 608, Empowered Defence Bonus: 1,170, Focused Defence Bonus: 1,062, Ranged Strength Bonus: 170, Power rating (Normal Damage): 2,631, Protection rating (Normal Damage): 778
- Nơi xuất hiện: [Kelsarin Wastes](areas.md#kelsarin-wastes) (area)
- Special attacks:
  - [Skirmish](attacks.md#skirmish) (25% mỗi lượt): 2× 100% normal damage (cách 250ms); pre-hit: Haste (2 lượt) → bản thân
- Passives:
  - **Rage**: gây Rage lên bản thân (khi bị đánh trúng)
- Tiền rơi: 200–770 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Dragon Javelin](../items/README.md) | 15–25 | 250/601 | 50% | 20.799% |
| [Kelsarin Javelin](../items/README.md) | 15–25 | 200/601 | 50% | 16.639% |
| [Blood Hawk Amulet](../items/README.md) | 1 | 150/601 | 50% | 12.479% |
| [Kelsarin Gloves](../items/README.md) | 1 | 1/601 | 50% | 0.083% |

### Sand Wurm

- Combat lv **92**, HP **12,000**, tốc độ đánh 3.4s, damage type Normal, element Earth
- Max hit: Melee/Crush: 541
- Armour 180, Ward 0, Power rating 2,611, Protection rating 1,129
- Skill levels: Hitpoints 1200, Attack 107, Strength 106, Defence 92, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,400, Stab Defence Bonus: 313, Slash Defence Bonus: 129, Crush Attack Bonus: 220, Crush Defence Bonus: 276, Block Defence Bonus: 386, Accurate Defence Bonus: 129, Powerful Defence Bonus: 276, Long-Range Defence Bonus: 202, Empowered Defence Bonus: 107, Focused Defence Bonus: 232, Melee Strength Bonus: 215, Armour: 180, Power rating (Normal Damage): 2,611, Protection rating (Normal Damage): 1,129
- Nơi xuất hiện: [Wurm Hunt](dungeons.md#wurm-hunt) (dungeon)
- Special attacks:
  - [Sand Glider](attacks.md#sand-glider) (25% mỗi lượt): 100% normal damage; pre-hit: Haste (2 lượt) → bản thân
  - [Sand Devour](attacks.md#sand-devour) (25% mỗi lượt): 10× 40% normal damage (cách 400ms)
  - [Sand Ambush](attacks.md#sand-ambush) (25% mỗi lượt): 0% normal damage; pre-hit: Vanished (2 lượt) → bản thân, Ambush → mục tiêu
- Passives:
  - **Sandstorm**: gây Sandstorm lên đối thủ (ở lần tấn công đầu tiên); gây Blinded (690 lượt) lên đối thủ (ở lần tấn công đầu tiên)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Storm Beast

- Combat lv **92**, HP **1,650**, tốc độ đánh 2.8s, damage type Normal, element Neutral
- Max hit: Melee/Crush: 491
- Armour 90, Ward 0, Power rating 2,620, Protection rating 850
- Skill levels: Hitpoints 165, Attack 107, Strength 107, Defence 92, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 542, Slash Defence Bonus: 230, Crush Attack Bonus: 176, Crush Defence Bonus: 479, Block Defence Bonus: 666, Accurate Defence Bonus: 230, Powerful Defence Bonus: 479, Long-Range Defence Bonus: 355, Empowered Defence Bonus: 196, Focused Defence Bonus: 410, Melee Strength Bonus: 187, Armour: 90, Power rating (Normal Damage): 2,620, Protection rating (Normal Damage): 850
- Nơi xuất hiện: [Storm Valley](areas.md#storm-valley) (area)
- Special attacks:
  - [Storm Surge](attacks.md#storm-surge) (25% mỗi lượt): 100% normal damage; on-hit: Storm Surge → mục tiêu
- Passives:
  - **Storm Wrapped**: 20% gây Stun (2 lượt) lên đối thủ (khi đánh trúng); 20% gây Stun (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 222–855 Gold Pieces
- Guaranteed drops: 1× [Large Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Rune Shield](../items/README.md) | 1–10 | 180/611 | 50% | 14.73% |
| [Storm Essence](../items/README.md) | 30–50 | 160/611 | 50% | 13.093% |
| [Dawnsteel Shield](../items/README.md) | 1–10 | 150/611 | 50% | 12.275% |
| [Dragon Shield](../items/README.md) | 1–10 | 120/611 | 50% | 9.82% |
| [Storm in a Bottle](../items/README.md) | 1 | 1/611 | 50% | 0.082% |

### Storm Dragon

- Combat lv **92**, HP **4,200**, tốc độ đánh 3s, damage type Normal, element Air
- Max hit: Ranged/Powerful: 495
- Armour 0, Ward 0, Power rating 2,631, Protection rating 940
- Skill levels: Hitpoints 420, Attack 1, Strength 1, Defence 93, Ranged 143, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 3,000, Stab Defence Bonus: 207, Slash Defence Bonus: 232, Crush Defence Bonus: 232, Block Defence Bonus: 295, Accurate Defence Bonus: 420, Powerful Attack Bonus: 307, Powerful Defence Bonus: 483, Long-Range Defence Bonus: 358, Empowered Defence Bonus: 1,062, Focused Defence Bonus: 1,170, Ranged Strength Bonus: 132, Power rating (Normal Damage): 2,631, Protection rating (Normal Damage): 940
- Nơi xuất hiện: [Storm Valley](areas.md#storm-valley) (area)
- Special attacks:
  - [Storm Dragonbreath](attacks.md#storm-dragonbreath) (25% mỗi lượt): 15× 25% normal damage (cách 150ms); on-hit: 30% Stun (2 lượt) → mục tiêu
- Passives:
  - **Storm Wrapped**: 20% gây Stun (2 lượt) lên đối thủ (khi đánh trúng); 20% gây Stun (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 280–1,080 Gold Pieces
- Guaranteed drops: 1× [Large Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Storm Dragonhide](../items/README.md) | 15–30 | 200/561 | 100% | 35.651% |
| [Dragon Bone Bolts](../items/README.md) | 10–20 | 180/561 | 100% | 32.086% |
| [Storm Essence](../items/README.md) | 40–60 | 180/561 | 100% | 32.086% |
| [Storm Dragonhide Vambraces](../items/README.md) | 1 | 1/561 | 100% | 0.178% |

### Storm Elemental

- Combat lv **92**, HP **1,560**, tốc độ đánh 2.8s, damage type Normal, element Air
- Max hit: Magic/Empowered: 406
- Armour 0, Ward 0, Power rating 2,611, Protection rating 810
- Skill levels: Hitpoints 156, Attack 1, Strength 1, Defence 92, Ranged 1, Magic 142
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Stab Defence Bonus: 603, Slash Defence Bonus: 541, Crush Defence Bonus: 603, Block Defence Bonus: 665, Accurate Defence Bonus: 168, Powerful Defence Bonus: 230, Long-Range Defence Bonus: 180, Empowered Attack Bonus: 253, Empowered Defence Bonus: 598, Focused Defence Bonus: 675, Spell Max Hit: 237, Power rating (Normal Damage): 2,611, Protection rating (Normal Damage): 810
- Nơi xuất hiện: [Storm Valley](areas.md#storm-valley) (area)
- Special attacks:
  - [Lightning Shock](attacks.md#lightning-shock) (25% mỗi lượt): 110% normal damage; on-hit: 30% Stun (2 lượt) → mục tiêu
- Passives:
  - **Storm Wrapped**: 20% gây Stun (2 lượt) lên đối thủ (khi đánh trúng); 20% gây Stun (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 210–810 Gold Pieces
- Guaranteed drops: 1× [Magic Dust](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Storm Elemental Core](../items/README.md) | 5–10 | 10/30 | 25% | 8.333% |
| [Storm Essence](../items/README.md) | 20–40 | 8/30 | 25% | 6.667% |
| [Air Rune](../items/README.md) | 50–100 | 4/30 | 25% | 3.333% |
| [Water Rune](../items/README.md) | 50–100 | 3/30 | 25% | 2.5% |
| [Elemental Wizard Robe](../items/README.md) | 1 | 3/30 | 25% | 2.5% |
| [Mystic Air Wand](../items/README.md) | 1 | 2/30 | 25% | 1.667% |

### Storm Fang

- Combat lv **92**, HP **1,480**, tốc độ đánh 2.4s, damage type Normal, element Air
- Max hit: Melee/Stab: 487
- Armour 0, Ward 0, Power rating 2,611, Protection rating 770
- Skill levels: Hitpoints 148, Attack 107, Strength 106, Defence 92, Ranged 1, Magic 1
- Stances: Stab (weight 1)
- Stats thô: Turn Interval: 2,400, Stab Attack Bonus: 188, Stab Defence Bonus: 478, Slash Defence Bonus: 528, Crush Defence Bonus: 292, Block Defence Bonus: 230, Accurate Defence Bonus: 354, Powerful Defence Bonus: 603, Long-Range Defence Bonus: 541, Empowered Defence Bonus: 410, Focused Defence Bonus: 196, Melee Strength Bonus: 187, Power rating (Normal Damage): 2,611, Protection rating (Normal Damage): 770
- Nơi xuất hiện: [Storm Valley](areas.md#storm-valley) (area)
- Special attacks:
  - [Stunning Slashes](attacks.md#stunning-slashes) (25% mỗi lượt): 3× 70% normal damage (cách 250ms); on-hit: 30% Stun (2 lượt) → mục tiêu
- Passives:
  - **Storm Wrapped**: 20% gây Stun (2 lượt) lên đối thủ (khi đánh trúng); 20% gây Stun (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 200–770 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Storm Fang](../items/README.md) | 5–10 | 10/30 | 25% | 8.333% |
| [Storm Essence](../items/README.md) | 20–40 | 8/30 | 25% | 6.667% |
| [Rune Dagger](../items/README.md) | 1–10 | 4/30 | 25% | 3.333% |
| [Dawnsteel Dagger](../items/README.md) | 1–10 | 3/30 | 25% | 2.5% |
| [Dragon Platebody](../items/README.md) | 1 | 3/30 | 25% | 2.5% |
| [Dragon Dagger](../items/README.md) | 1–10 | 2/30 | 25% | 1.667% |

### Storm Lynx

- Combat lv **92**, HP **1,400**, tốc độ đánh 2.6s, damage type Normal, element Air
- Max hit: Ranged/Powerful: 486
- Armour 0, Ward 0, Power rating 2,611, Protection rating 730
- Skill levels: Hitpoints 140, Attack 1, Strength 1, Defence 92, Ranged 142, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 205, Slash Defence Bonus: 230, Crush Defence Bonus: 230, Block Defence Bonus: 292, Accurate Defence Bonus: 416, Powerful Attack Bonus: 304, Powerful Defence Bonus: 478, Long-Range Defence Bonus: 354, Empowered Defence Bonus: 1,052, Focused Defence Bonus: 1,159, Ranged Strength Bonus: 130, Power rating (Normal Damage): 2,611, Protection rating (Normal Damage): 730
- Nơi xuất hiện: [Storm Valley](areas.md#storm-valley) (area)
- Special attacks:
  - [Storm Zap](attacks.md#storm-zap) (25% mỗi lượt): 2× 50% normal damage (cách 350ms); on-hit: 35% Stun (2 lượt) → mục tiêu
- Passives:
  - **Storm Wrapped**: 20% gây Stun (2 lượt) lên đối thủ (khi đánh trúng); 20% gây Stun (2 lượt) lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 189–730 Gold Pieces
- Guaranteed drops: 1× [Big Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Storm Lynx Hide](../items/README.md) | 10–25 | 10/30 | 25% | 8.333% |
| [Storm Essence](../items/README.md) | 20–40 | 8/30 | 25% | 6.667% |
| [Emerald Bolts](../items/README.md) | 25–50 | 4/30 | 25% | 3.333% |
| [Diamond Bolts](../items/README.md) | 25–50 | 3/30 | 25% | 2.5% |
| [Caribou Leather Body](../items/README.md) | 1 | 3/30 | 25% | 2.5% |
| [Gold Emerald Amulet](../items/README.md) | 1–5 | 2/30 | 25% | 1.667% |

### Bramble Serpent

- Combat lv **93**, HP **16,000**, tốc độ đánh 3.1s, damage type Normal, element Neutral
- Max hit: Melee/Block: 630
- Armour 120, Ward 0, Power rating 2,654, Protection rating 1,142
- Skill levels: Hitpoints 1600, Attack 109, Strength 108, Defence 93, Ranged 1, Magic 1
- Stances: Block (weight 1)
- Stats thô: Turn Interval: 3,100, Block Attack Bonus: 264, Melee Strength Bonus: 256, Stab Defence Bonus: 466, Slash Defence Bonus: 167, Block Defence Bonus: 429, Crush Defence Bonus: 351, Accurate Defence Bonus: 447, Powerful Defence Bonus: 373, Long-Range Defence Bonus: 466, Empowered Defence Bonus: 311, Focused Defence Bonus: 406, Armour: 120, Power rating (Normal Damage): 2,654, Protection rating (Normal Damage): 1,142
- Nơi xuất hiện: –
- Special attacks:
  - [Coiled Trap](attacks.md#coiled-trap) (40% mỗi lượt): 100% normal damage; on-hit: Ensnared (2 lượt) → mục tiêu, Sting → mục tiêu
  - [Protective Coil](attacks.md#protective-coil) (25% mỗi lượt): 0% normal damage; pre-hit: Protective Coil → bản thân
  - [Wrapped Coil](attacks.md#wrapped-coil) (15% mỗi lượt): 8× 30% normal damage (cách 200ms); on-hit: 50% Stun (1 lượt) → mục tiêu
- Passives:
  - **Thornhide**: +40% Attack damage reflect
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Kelsarin Archer

- Combat lv **93**, HP **1,560**, tốc độ đánh 2.7s, damage type Normal, element Earth
- Max hit: Ranged/Long-Range: 593
- Armour 0, Ward 0, Power rating 2,645, Protection rating 818
- Skill levels: Hitpoints 156, Attack 1, Strength 1, Defence 93, Ranged 144, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Defence Bonus: 208, Slash Defence Bonus: 170, Crush Defence Bonus: 233, Block Defence Bonus: 233, Accurate Defence Bonus: 421, Powerful Defence Bonus: 610, Long-Range Attack Bonus: 308, Long-Range Defence Bonus: 484, Empowered Defence Bonus: 1,173, Focused Defence Bonus: 1,064, Ranged Strength Bonus: 170, Power rating (Normal Damage): 2,645, Protection rating (Normal Damage): 818
- Nơi xuất hiện: [Kelsarin Wastes](areas.md#kelsarin-wastes) (area)
- Special attacks:
  - [Ensaring Scattershot](attacks.md#ensaring-scattershot) (25% mỗi lượt): 5× 50% normal damage (cách 400ms); on-hit: Ensnared (3 lượt) → mục tiêu
- Passives:
  - **Rage**: gây Rage lên bản thân (khi bị đánh trúng)
- Tiền rơi: 210–810 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Dragon Arrows](../items/README.md) | 15–25 | 200/631 | 50% | 15.848% |
| [Dragon Bone Arrow](../items/README.md) | 15–25 | 180/631 | 50% | 14.263% |
| [Spectre Arrows](../items/README.md) | 15–25 | 150/631 | 50% | 11.886% |
| [Caribou Leather Chaps](../items/README.md) | 1 | 100/631 | 50% | 7.924% |
| [Kelsarin Bow](../items/README.md) | 1 | 1/631 | 50% | 0.079% |

### Kelsarin Mauler

- Combat lv **93**, HP **1,520**, tốc độ đánh 3.3s, damage type Normal, element Earth
- Max hit: Melee/Crush: 594
- Armour 0, Ward 0, Power rating 2,654, Protection rating 818
- Skill levels: Hitpoints 152, Attack 109, Strength 108, Defence 93, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,300, Stab Defence Bonus: 548, Slash Defence Bonus: 233, Crush Attack Bonus: 178, Crush Defence Bonus: 485, Block Defence Bonus: 674, Accurate Defence Bonus: 233, Powerful Defence Bonus: 485, Long-Range Defence Bonus: 359, Empowered Defence Bonus: 198, Focused Defence Bonus: 415, Melee Strength Bonus: 238, Power rating (Normal Damage): 2,654, Protection rating (Normal Damage): 818
- Nơi xuất hiện: [Kelsarin Wastes](areas.md#kelsarin-wastes) (area)
- Special attacks:
  - [Crushing Blow](attacks.md#crushing-blow) (15% mỗi lượt): 100% max hit; on-hit: Staggered (2 lượt) → mục tiêu
- Passives:
  - **Rage**: gây Rage lên bản thân (khi bị đánh trúng)
- Tiền rơi: 205–790 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Gold Ruby Amulet](../items/README.md) | 1 | 300/701 | 50% | 21.398% |
| [Dragon Gloves](../items/README.md) | 1 | 200/701 | 50% | 14.265% |
| [Dragon Mallet](../items/README.md) | 1 | 150/701 | 50% | 10.699% |
| [Beastslayer Bottoms IV](../items/README.md) | 1 | 50/701 | 50% | 3.566% |
| [Kelsarin Maul](../items/README.md) | 1 | 1/701 | 50% | 0.071% |

### Kelsarin Wastelander

- Combat lv **93**, HP **1,450**, tốc độ đánh 2.6s, damage type Normal, element Neutral
- Max hit: Melee/Slash: 471
- Armour 0, Ward 0, Power rating 2,636, Protection rating 778
- Skill levels: Hitpoints 145, Attack 108, Strength 107, Defence 93, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 232, Slash Attack Bonus: 177, Slash Defence Bonus: 483, Crush Defence Bonus: 546, Block Defence Bonus: 509, Accurate Defence Bonus: 571, Powerful Defence Bonus: 358, Long-Range Defence Bonus: 672, Empowered Defence Bonus: 414, Focused Defence Bonus: 198, Melee Strength Bonus: 177, Power rating (Normal Damage): 2,636, Protection rating (Normal Damage): 778
- Nơi xuất hiện: [Kelsarin Wastes](areas.md#kelsarin-wastes) (area)
- Special attacks:
  - [PowerSlashes](attacks.md#power-slashes) (25% mỗi lượt): 75% normal damage (cách 300ms); 100% normal damage (cách 300ms); 125% normal damage (cách 500ms)
- Passives:
  - **Rage**: gây Rage lên bản thân (khi bị đánh trúng)
- Tiền rơi: 196–755 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Steel Bar](../items/README.md) | 10–20 | 150/541 | 50% | 13.863% |
| [Runite Bar](../items/README.md) | 5–10 | 120/541 | 50% | 11.091% |
| [Bone Casing](../items/README.md) | 75–150 | 120/541 | 50% | 11.091% |
| [Dragon Scimitar](../items/README.md) | 1–3 | 90/541 | 50% | 8.318% |
| [Scabjaw Beast Amulet](../items/README.md) | 1 | 60/541 | 50% | 5.545% |
| [Kelsarin War Mask](../items/README.md) | 1 | 1/541 | 50% | 0.092% |

### Dracolith

- Combat lv **94**, HP **1,250**, tốc độ đánh 3.2s, damage type Normal, element Fire
- Max hit: Ranged/Powerful: 536
- Armour 75, Ward 0, Power rating 2,666, Protection rating 704
- Skill levels: Hitpoints 125, Attack 1, Strength 1, Defence 94, Ranged 145, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 3,200, Stab Defence Bonus: 74, Slash Defence Bonus: 85, Crush Defence Bonus: 85, Block Defence Bonus: 110, Accurate Defence Bonus: 162, Powerful Attack Bonus: 259, Powerful Defence Bonus: 188, Long-Range Defence Bonus: 136, Empowered Defence Bonus: 416, Focused Defence Bonus: 459, Ranged Strength Bonus: 146, Armour: 75, Power rating (Normal Damage): 2,666, Protection rating (Normal Damage): 704
- Nơi xuất hiện: [Dracolith Caverns](areas.md#dracolith-caverns) (area)
- Special attacks:
  - [Dracolith Fireblast](attacks.md#dracolith-fireblast) (30% mỗi lượt): 100% normal damage; on-hit: 50% Burn → mục tiêu
- Passives:
  - **Dracolith**: +100% chance to ignore Burn; 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 211–812 Gold Pieces
- Guaranteed drops: 1× [Large Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Stone](../items/README.md) | 1–40 | 150/576 | 60% | 15.625% |
| [Coal](../items/README.md) | 1–40 | 125/576 | 60% | 13.021% |
| [Molten Glass](../items/README.md) | 1–40 | 125/576 | 60% | 13.021% |
| [Runite Ore](../items/README.md) | 1–40 | 100/576 | 60% | 10.417% |
| [Dragonite Ore](../items/README.md) | 1–40 | 75/576 | 60% | 7.812% |
| [Dracolith Boots](../items/README.md) | 1 | 1/576 | 60% | 0.104% |

### Dracolith Wyrm

- Combat lv **94**, HP **1,280**, tốc độ đánh 3.2s, damage type Normal, element Fire
- Max hit: Magic/Empowered: 536
- Armour 85, Ward 0, Power rating 2,666, Protection rating 704
- Skill levels: Hitpoints 128, Attack 1, Strength 1, Defence 94, Ranged 1, Magic 145
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 3,200, Stab Defence Bonus: 239, Slash Defence Bonus: 213, Crush Defence Bonus: 239, Block Defence Bonus: 265, Accurate Defence Bonus: 59, Powerful Defence Bonus: 85, Long-Range Defence Bonus: 64, Empowered Attack Bonus: 215, Empowered Defence Bonus: 235, Focused Defence Bonus: 266, Armour: 85, Spell Max Hit: 310, Power rating (Normal Damage): 2,666, Protection rating (Normal Damage): 704
- Nơi xuất hiện: [Dracolith Caverns](areas.md#dracolith-caverns) (area)
- Special attacks:
  - [Dracolith Fireblast](attacks.md#dracolith-fireblast) (30% mỗi lượt): 100% normal damage; on-hit: 50% Burn → mục tiêu
- Passives:
  - **Dracolith**: +100% chance to ignore Burn; 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 215–830 Gold Pieces
- Guaranteed drops: 1× [Large Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Gold Bar](../items/README.md) | 1–40 | 150/576 | 60% | 15.625% |
| [Coal](../items/README.md) | 1–40 | 125/576 | 60% | 13.021% |
| [Molten Glass](../items/README.md) | 1–40 | 125/576 | 60% | 13.021% |
| [Fire Rune](../items/README.md) | 1–150 | 100/576 | 60% | 10.417% |
| [Dragonite Ore](../items/README.md) | 1–40 | 75/576 | 60% | 7.812% |
| [Dracolith Gauntlets](../items/README.md) | 1 | 1/576 | 60% | 0.104% |

### Kelsarin Warmage

- Combat lv **94**, HP **1,590**, tốc độ đánh 2.7s, damage type Normal, element Earth
- Max hit: Magic/Empowered: 593
- Armour 0, Ward 0, Power rating 2,666, Protection rating 827
- Skill levels: Hitpoints 159, Attack 1, Strength 1, Defence 94, Ranged 1, Magic 145
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,700, Stab Defence Bonus: 616, Slash Defence Bonus: 552, Crush Defence Bonus: 616, Block Defence Bonus: 679, Accurate Defence Bonus: 172, Powerful Defence Bonus: 235, Long-Range Defence Bonus: 184, Empowered Attack Bonus: 258, Empowered Defence Bonus: 611, Focused Defence Bonus: 690, Spell Max Hit: 343, Power rating (Normal Damage): 2,666, Protection rating (Normal Damage): 827
- Nơi xuất hiện: [Kelsarin Wastes](areas.md#kelsarin-wastes) (area)
- Special attacks:
  - [Boulder Blast](attacks.md#boulder-blast) (25% mỗi lượt): 2× 72.5% normal damage (cách 1000ms); on-hit: Exposed (3 lượt) → mục tiêu
- Passives:
  - **Rage**: gây Rage lên bản thân (khi bị đánh trúng)
- Tiền rơi: 214–825 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Earth Rune](../items/README.md) | 20–40 | 225/771 | 50% | 14.591% |
| [Air Rune](../items/README.md) | 20–40 | 225/771 | 50% | 14.591% |
| [Soul Rune](../items/README.md) | 20–40 | 150/771 | 50% | 9.728% |
| [Elemental Wizard Bottoms](../items/README.md) | 1 | 85/771 | 50% | 5.512% |
| [Earth Fury Staff](../items/README.md) | 1 | 85/771 | 50% | 5.512% |
| [Kelsarin Staff](../items/README.md) | 1 | 1/771 | 50% | 0.065% |

### Krakeling

- Combat lv **94**, HP **2,550**, tốc độ đánh 3s, damage type Normal, element Water
- Max hit: Melee/Crush: 490
- Armour 0, Ward 0, Power rating 2,679, Protection rating 950
- Skill levels: Hitpoints 255, Attack 105, Strength 114, Defence 94, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,000, Stab Defence Bonus: 554, Slash Defence Bonus: 236, Crush Attack Bonus: 183, Crush Defence Bonus: 490, Block Defence Bonus: 681, Accurate Defence Bonus: 236, Powerful Defence Bonus: 490, Long-Range Defence Bonus: 363, Empowered Defence Bonus: 201, Focused Defence Bonus: 420, Melee Strength Bonus: 173, Power rating (Normal Damage): 2,679, Protection rating (Normal Damage): 950
- Nơi xuất hiện: [Drowned Abyss](areas.md#drowned-abyss) (area), [Kraken's Domain](dungeons.md#kraken-s-domain) (dungeon)
- Special attacks:
  - [Kraken Slam](attacks.md#kraken-slam) (30% mỗi lượt): 100% max hit; on-hit: 60% Stun → mục tiêu
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: 339–1,305 Gold Pieces
- Guaranteed drops: 1× [Large Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Adamant Shield](../items/README.md) | 1–10 | 150/381 | 20% | 7.874% |
| [Rune Shield](../items/README.md) | 1–10 | 100/381 | 20% | 5.249% |
| [Dragon Shield](../items/README.md) | 1–10 | 70/381 | 20% | 3.675% |
| [Super Resilience Potion P2-B](../items/README.md) | 50–200 | 40/381 | 20% | 2.1% |
| [Gold Diamond Amulet](../items/README.md) | 10–150 | 20/381 | 20% | 1.05% |
| [Krakeling Shield](../items/README.md) | 1 | 1/381 | 20% | 0.052% |

### Dracolith Ravager

- Combat lv **95**, HP **1,330**, tốc độ đánh 3.2s, damage type Normal, element Fire
- Max hit: Melee/Crush: 538
- Armour 100, Ward 0, Power rating 2,695, Protection rating 753
- Skill levels: Hitpoints 133, Attack 110, Strength 110, Defence 95, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,200, Stab Defence Bonus: 216, Slash Defence Bonus: 86, Crush Attack Bonus: 152, Crush Defence Bonus: 190, Block Defence Bonus: 268, Accurate Defence Bonus: 86, Powerful Defence Bonus: 190, Long-Range Defence Bonus: 138, Empowered Defence Bonus: 69, Focused Defence Bonus: 157, Melee Strength Bonus: 205, Armour: 100, Power rating (Normal Damage): 2,695, Protection rating (Normal Damage): 753
- Nơi xuất hiện: [Dracolith Caverns](areas.md#dracolith-caverns) (area)
- Special attacks:
  - [Dracolith Ravage](attacks.md#dracolith-ravage) (30% mỗi lượt): 3× 100% normal damage (cách 500ms); on-hit: 50% Burn → mục tiêu
- Passives:
  - **Dracolith**: +100% chance to ignore Burn; 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 224–862 Gold Pieces
- Guaranteed drops: 1× [Large Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Coal](../items/README.md) | 1–50 | 200/771 | 50% | 12.97% |
| [Molten Glass](../items/README.md) | 1–50 | 200/771 | 50% | 12.97% |
| [Gold Bar](../items/README.md) | 1–50 | 150/771 | 50% | 9.728% |
| [Uncut Diamond](../items/README.md) | 1–50 | 100/771 | 50% | 6.485% |
| [Dragonite Ore](../items/README.md) | 1–50 | 80/771 | 50% | 5.188% |
| [Geode](../items/README.md) | 1 | 40/771 | 50% | 2.594% |
| [Dracolith Ravager Scale](../items/README.md) | 1 | 1/771 | 50% | 0.065% |

### Dracolith Spitfire

- Combat lv **95**, HP **1,360**, tốc độ đánh 3.2s, damage type Normal, element Fire
- Max hit: Ranged/Accurate: 540
- Armour 100, Ward 0, Power rating 2,700, Protection rating 753
- Skill levels: Hitpoints 136, Attack 1, Strength 1, Defence 95, Ranged 147, Magic 1
- Stances: Accurate (weight 1)
- Stats thô: Turn Interval: 3,200, Stab Defence Bonus: 112, Slash Defence Bonus: 60, Crush Defence Bonus: 112, Block Defence Bonus: 86, Accurate Attack Bonus: 262, Accurate Defence Bonus: 190, Powerful Defence Bonus: 138, Long-Range Defence Bonus: 242, Empowered Defence Bonus: 464, Focused Defence Bonus: 421, Ranged Strength Bonus: 145, Armour: 100, Power rating (Normal Damage): 2,700, Protection rating (Normal Damage): 753
- Nơi xuất hiện: [Dracolith Caverns](areas.md#dracolith-caverns) (area)
- Special attacks:
  - [Dracolith Spitfire](attacks.md#dracolith-spitfire) (30% mỗi lượt): 4× 75% normal damage (cách 400ms); on-hit: 50% Burn → mục tiêu
- Passives:
  - **Dracolith**: +100% chance to ignore Burn; 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 228–880 Gold Pieces
- Guaranteed drops: 1× [Large Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Coal](../items/README.md) | 1–50 | 200/791 | 65% | 16.435% |
| [Molten Glass](../items/README.md) | 1–50 | 200/791 | 65% | 16.435% |
| [Gold Bar](../items/README.md) | 1–50 | 150/791 | 65% | 12.326% |
| [Diamond Bolts](../items/README.md) | 1–50 | 100/791 | 65% | 8.217% |
| [Dragonite Ore](../items/README.md) | 1–50 | 100/791 | 65% | 8.217% |
| [Geode](../items/README.md) | 1 | 40/791 | 65% | 3.287% |
| [Dracolith Spitfire Scale](../items/README.md) | 1 | 1/791 | 65% | 0.082% |

### Dracolith Tyrant

- Combat lv **95**, HP **1,480**, tốc độ đánh 3.2s, damage type Normal, element Fire
- Max hit: Magic/Empowered: 433
- Armour 100, Ward 0, Power rating 2,707, Protection rating 803
- Skill levels: Hitpoints 148, Attack 1, Strength 1, Defence 96, Ranged 1, Magic 147
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 3,200, Stab Defence Bonus: 244, Slash Defence Bonus: 217, Crush Defence Bonus: 244, Block Defence Bonus: 270, Accurate Defence Bonus: 60, Powerful Defence Bonus: 86, Long-Range Defence Bonus: 65, Empowered Attack Bonus: 219, Empowered Defence Bonus: 239, Focused Defence Bonus: 271, Armour: 100, Spell Max Hit: 249, Power rating (Normal Damage): 2,707, Protection rating (Normal Damage): 803
- Nơi xuất hiện: [Dracolith Caverns](areas.md#dracolith-caverns) (area)
- Special attacks:
  - [Dracolith Flameburst](attacks.md#dracolith-flameburst) (30% mỗi lượt): 2× 62.5% normal damage (cách 550ms); on-hit: 20% Burn → mục tiêu
- Passives:
  - **Dracolith**: +100% chance to ignore Burn; 30% gây Burn lên đối thủ (khi bị đánh trúng)
- Tiền rơi: 235–905 Gold Pieces
- Guaranteed drops: 1× [Large Dragon Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Coal](../items/README.md) | 1–50 | 200/651 | 75% | 23.041% |
| [Gold Bar](../items/README.md) | 1–50 | 150/651 | 75% | 17.281% |
| [Dragonite Ore](../items/README.md) | 1–50 | 80/651 | 75% | 9.217% |
| [Molten Glass](../items/README.md) | 1–50 | 80/651 | 75% | 9.217% |
| [Earth Rune](../items/README.md) | 1–100 | 50/651 | 75% | 5.76% |
| [Fire Rune](../items/README.md) | 1–100 | 50/651 | 75% | 5.76% |
| [Geode](../items/README.md) | 1 | 40/651 | 75% | 4.608% |
| [Dracolith Tyrant Scale](../items/README.md) | 1 | 1/651 | 75% | 0.115% |

### Drowned Flayer

- Combat lv **95**, HP **2,470**, tốc độ đánh 2.6s, damage type Normal, element Water
- Max hit: Melee/Slash: 544
- Armour 0, Ward 0, Power rating 2,688, Protection rating 950
- Skill levels: Hitpoints 247, Attack 110, Strength 110, Defence 94, Ranged 1, Magic 1
- Stances: Slash (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 236, Slash Attack Bonus: 181, Slash Defence Bonus: 491, Crush Defence Bonus: 555, Block Defence Bonus: 516, Accurate Defence Bonus: 580, Powerful Defence Bonus: 364, Long-Range Defence Bonus: 682, Empowered Defence Bonus: 420, Focused Defence Bonus: 201, Melee Strength Bonus: 208, Power rating (Normal Damage): 2,688, Protection rating (Normal Damage): 950
- Nơi xuất hiện: [Drowned Abyss](areas.md#drowned-abyss) (area)
- Special attacks:
  - [Flaying Grasp](attacks.md#flaying-grasp) (30% mỗi lượt): 2× 85% normal damage (cách 650ms); on-hit: 30% Slowed (2 lượt) → mục tiêu
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: 329–1,265 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Adamant Scimitar](../items/README.md) | 1–20 | 150/381 | 20% | 7.874% |
| [Rune Scimitar](../items/README.md) | 1–20 | 100/381 | 20% | 5.249% |
| [Dragon Scimitar](../items/README.md) | 1–20 | 70/381 | 20% | 3.675% |
| [Super Melee Potion P2-B](../items/README.md) | 50–250 | 40/381 | 20% | 2.1% |
| [Gold Diamond Ring](../items/README.md) | 10–150 | 20/381 | 20% | 1.05% |
| [Flaying Grasp Whip](../items/README.md) | 1 | 1/381 | 20% | 0.052% |

### Drowned One

- Combat lv **95**, HP **2,100**, tốc độ đánh 2.6s, damage type Normal, element Water
- Max hit: Magic/Focused: 544
- Armour 0, Ward 0, Power rating 2,693, Protection rating 950
- Skill levels: Hitpoints 210, Attack 1, Strength 1, Defence 94, Ranged 1, Magic 147
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 555, Slash Defence Bonus: 619, Crush Defence Bonus: 300, Block Defence Bonus: 619, Accurate Defence Bonus: 173, Powerful Defence Bonus: 109, Long-Range Defence Bonus: 236, Empowered Defence Bonus: 535, Focused Attack Bonus: 260, Focused Defence Bonus: 614, Spell Max Hit: 313, Power rating (Normal Damage): 2,693, Protection rating (Normal Damage): 950
- Nơi xuất hiện: [Drowned Abyss](areas.md#drowned-abyss) (area)
- Special attacks:
  - [Mind Shatter](attacks.md#mind-shatter) (30% mỗi lượt): 2× 75% normal damage (cách 700ms); on-hit: Mind Drain (2 lượt) → mục tiêu
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: 280–1,080 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Water Rune](../items/README.md) | 50–150 | 125/371 | 20% | 6.739% |
| [Decay Rune](../items/README.md) | 50–150 | 90/371 | 20% | 4.852% |
| [Soul Rune](../items/README.md) | 50–150 | 65/371 | 20% | 3.504% |
| [Super Magic Potion P2-B](../items/README.md) | 50–250 | 40/371 | 20% | 2.156% |
| [Water Fury Wand](../items/README.md) | 1–20 | 35/371 | 20% | 1.887% |
| [Raw Glowing Squid](../items/README.md) | 50–100 | 15/371 | 20% | 0.809% |
| [Mind Shatter Wand](../items/README.md) | 1 | 1/371 | 20% | 0.054% |

### Drowned Vessel

- Combat lv **95**, HP **2,150**, tốc độ đánh 2.6s, damage type Normal, element Water
- Max hit: Ranged/Long-Range: 435
- Armour 0, Ward 0, Power rating 2,693, Protection rating 950
- Skill levels: Hitpoints 215, Attack 1, Strength 1, Defence 94, Ranged 147, Magic 1
- Stances: Long-Range (weight 1)
- Stats thô: Turn Interval: 2,600, Stab Defence Bonus: 211, Slash Defence Bonus: 173, Crush Defence Bonus: 236, Block Defence Bonus: 236, Accurate Defence Bonus: 428, Powerful Defence Bonus: 619, Long-Range Attack Bonus: 313, Long-Range Defence Bonus: 491, Empowered Defence Bonus: 1,190, Focused Defence Bonus: 1,080, Ranged Strength Bonus: 104, Power rating (Normal Damage): 2,693, Protection rating (Normal Damage): 950
- Nơi xuất hiện: [Drowned Abyss](areas.md#drowned-abyss) (area)
- Special attacks:
  - [Psychic Blast](attacks.md#psychic-blast) (30% mỗi lượt): 125% normal damage; on-hit: Blinded (2 lượt) → mục tiêu, Exposed (2 lượt) → mục tiêu
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: 287–1,105 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Ruby Bolts](../items/README.md) | 20–40 | 125/371 | 20% | 6.739% |
| [Emerald Bolts](../items/README.md) | 20–40 | 90/371 | 20% | 4.852% |
| [Diamond Bolts](../items/README.md) | 20–40 | 65/371 | 20% | 3.504% |
| [Super Ranged Potion P2-B](../items/README.md) | 50–250 | 40/371 | 20% | 2.156% |
| [Dragon Crossbow](../items/README.md) | 8–16 | 35/371 | 20% | 1.887% |
| [Gold Bar](../items/README.md) | 300–500 | 15/371 | 20% | 0.809% |
| [Psychic Blast Crossbow](../items/README.md) | 1 | 1/371 | 20% | 0.054% |

### Soulsmith Corruptor

- Combat lv **95**, HP **15,000**, tốc độ đánh 2.9s, damage type Normal, element Water
- Max hit: Magic/Empowered: 851
- Armour 0, Ward 0, Power rating 2,714, Protection rating 1,166
- Skill levels: Hitpoints 1500, Attack 1, Strength 1, Defence 95, Ranged 1, Magic 148
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,900, Empowered Attack Bonus: 361, Stab Defence Bonus: 476, Slash Defence Bonus: 458, Block Defence Bonus: 495, Crush Defence Bonus: 476, Accurate Defence Bonus: 142, Powerful Defence Bonus: 362, Long-Range Defence Bonus: 347, Empowered Defence Bonus: 438, Focused Defence Bonus: 444, Spell Max Hit: 488, Power rating (Normal Damage): 2,714, Protection rating (Normal Damage): 1,166
- Nơi xuất hiện: –
- Special attacks:
  - [Plague Blast](attacks.md#plague-blast) (40% mỗi lượt): 5× 75% normal damage (cách 250ms); on-hit: 50% Poison → mục tiêu
  - [Wither](attacks.md#wither) (25% mỗi lượt): 100% normal damage; on-hit: Wither (3 lượt) → mục tiêu
  - [Corrupt](attacks.md#corrupt) (15% mỗi lượt): 100% normal damage; on-hit: Corrupt (3 lượt) → mục tiêu
- Passives:
  - **Plague Touch**: gây Plague Touch lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Drowned Overmind

- Combat lv **96**, HP **2,600**, tốc độ đánh 3s, damage type Normal, element Water
- Max hit: Magic/Focused: 546
- Armour 0, Ward 0, Power rating 2,720, Protection rating 950
- Skill levels: Hitpoints 260, Attack 1, Strength 1, Defence 94, Ranged 1, Magic 149
- Stances: Focused (weight 1)
- Stats thô: Turn Interval: 3,000, Stab Defence Bonus: 558, Slash Defence Bonus: 622, Crush Defence Bonus: 302, Block Defence Bonus: 622, Accurate Defence Bonus: 174, Powerful Defence Bonus: 110, Long-Range Defence Bonus: 238, Empowered Defence Bonus: 538, Focused Attack Bonus: 262, Focused Defence Bonus: 617, Spell Max Hit: 312, Power rating (Normal Damage): 2,720, Protection rating (Normal Damage): 950
- Nơi xuất hiện: [Drowned Abyss](areas.md#drowned-abyss) (area)
- Special attacks:
  - [Mind Crush](attacks.md#mind-crush) (30% mỗi lượt): 100% max hit; on-hit: Mind Drain (2 lượt) → mục tiêu, Exposed (2 lượt) → mục tiêu
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: 345–1,330 Gold Pieces
- Guaranteed drops: 1× [Bone](../items/README.md)

**Drop table** (% = Chance bảng × weight / tổng weight)

| Item | Số lượng | Weight | Chance bảng | Tỉ lệ rơi |
|---|---|---|---|---|
| [Water Rune](../items/README.md) | 100–200 | 150/381 | 20% | 7.874% |
| [Blood Rune](../items/README.md) | 100–200 | 100/381 | 20% | 5.249% |
| [Soul Rune](../items/README.md) | 100–200 | 70/381 | 20% | 3.675% |
| [Jadestone](../items/README.md) | 25–50 | 40/381 | 20% | 2.1% |
| [Fire Fury Wand](../items/README.md) | 1–50 | 20/381 | 20% | 1.05% |
| [Drowned Orb](../items/README.md) | 1 | 1/381 | 20% | 0.052% |

### Kraken, the Drowned Overlord

- Combat lv **96**, HP **19,000**, tốc độ đánh 4.2s, damage type Normal, element Water
- Max hit: Magic/Empowered: 461
- Armour 0, Ward 0, Power rating 2,734, Protection rating 1,154
- Skill levels: Hitpoints 1900, Attack 1, Strength 1, Defence 94, Ranged 1, Magic 150
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 4,200, Stab Defence Bonus: 719, Slash Defence Bonus: 645, Crush Defence Bonus: 719, Block Defence Bonus: 793, Accurate Defence Bonus: 203, Powerful Defence Bonus: 276, Long-Range Defence Bonus: 217, Empowered Attack Bonus: 330, Empowered Defence Bonus: 714, Focused Defence Bonus: 806, Spell Max Hit: 263, Power rating (Normal Damage): 2,734, Protection rating (Normal Damage): 1,154
- Nơi xuất hiện: [Kraken's Domain](dungeons.md#kraken-s-domain) (dungeon)
- Special attacks:
  - [Kraken Slam](attacks.md#kraken-slam) (30% mỗi lượt): 100% max hit; on-hit: 60% Stun → mục tiêu
  - [Mind Shatter](attacks.md#mind-shatter) (30% mỗi lượt): 2× 75% normal damage (cách 700ms); on-hit: Mind Drain (2 lượt) → mục tiêu
  - [Dark Abyss](attacks.md#dark-abyss) (10% mỗi lượt): 8× 35% normal damage (cách 250ms); on-hit: 20% Sleep (2 lượt) → mục tiêu
- Passives:
  - **Hivemind**: gây Hivemind lên bản thân (khi tấn công)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Lunar Entity

- Combat lv **97**, HP **19,000**, tốc độ đánh 3.2s, damage type Normal, element Neutral
- Max hit: Ranged/Powerful: 540
- Armour 0, Ward 30, Power rating 2,769, Protection rating 1,190
- Skill levels: Hitpoints 1900, Attack 1, Strength 1, Defence 97, Ranged 151, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 3,200, Powerful Attack Bonus: 442, Ranged Strength Bonus: 140, Stab Defence Bonus: 362, Slash Defence Bonus: 369, Block Defence Bonus: 389, Crush Defence Bonus: 136, Accurate Defence Bonus: 428, Powerful Defence Bonus: 447, Long-Range Defence Bonus: 408, Empowered Defence Bonus: 459, Focused Defence Bonus: 464, Maximum Ward: 30, Power rating (Normal Damage): 2,769, Protection rating (Normal Damage): 1,190
- Nơi xuất hiện: –
- Special attacks:
  - [Moonstrike](attacks.md#moonstrike) (40% mỗi lượt): 110% normal damage; pre-hit: Phantasm (1 lượt) → bản thân
  - [Heavy Moonray](attacks.md#heavy-moonray) (35% mỗi lượt): 8× 50% normal damage (cách 200ms); on-hit: 30% Slowed (1 lượt) → mục tiêu
  - [Celestial Intervention](attacks.md#celestial-intervention) (10% mỗi lượt): 100% normal damage (cách 3600ms); on-hit: 15% Sleep (2 lượt) → mục tiêu
- Passives:
  - **Moonlight Touch**: 5% gây Starblighted (1 lượt) lên đối thủ (khi đánh trúng); 5% gây Sleep (1 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Malformed Blood Titan - Phase 1

- Combat lv **99**, HP **28,000**, tốc độ đánh 3.8s, damage type Normal, element Water
- Max hit: Melee/Crush: 719
- Armour 0, Ward 0, Power rating 2,824, Protection rating 1,215
- Skill levels: Hitpoints 2800, Attack 115, Strength 116, Defence 99, Ranged 1, Magic 1
- Stances: Crush (weight 1)
- Stats thô: Turn Interval: 3,800, Crush Attack Bonus: 469, Melee Strength Bonus: 280, Stab Defence Bonus: 942, Slash Defence Bonus: 750, Block Defence Bonus: 1,018, Crush Defence Bonus: 903, Accurate Defence Bonus: 750, Powerful Defence Bonus: 903, Long-Range Defence Bonus: 826, Empowered Defence Bonus: 715, Focused Defence Bonus: 857, Power rating (Normal Damage): 2,824, Protection rating (Normal Damage): 1,215
- Nơi xuất hiện: –
- Special attacks:
  - [Hemosurge](attacks.md#hemosurge) (35% mỗi lượt): 100% max hit; on-hit: Deep Wound (2 stack) → mục tiêu, Bleed → mục tiêu
  - [Devouring Blood](attacks.md#devouring-blood) (25% mỗi lượt): 100% max hit; pre-hit: Drain (1 lượt) → bản thân; on-hit: Bleed → mục tiêu, Melding (99 lượt) → mục tiêu
  - [Blood Torrent](attacks.md#blood-torrent) (20% mỗi lượt): 5× 60% normal damage (cách 450ms); on-hit: 50% Blinded (3 lượt) → mục tiêu, Bleed Weak → mục tiêu
  - [Malformed Sunder](attacks.md#malformed-sunder) (20% mỗi lượt): 180% max hit; on-hit: 75% Staggered (3 lượt) → mục tiêu, Stun (1 lượt) → bản thân
- Passives:
  - **Malformed Blood Titan**: +30% of max hit as min hit; +1% Bleed lifesteal; +75% chance to ignore Stun; +75% chance to ignore Sleep; +75% chance to ignore Bleed; 25% gây Exposed (2 lượt) lên bản thân (khi đánh trúng); gây Malformed lên bản thân (đầu trận)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Malformed Blood Titan - Phase 2

- Combat lv **99**, HP **28,000**, tốc độ đánh 3.8s, damage type Normal, element Water
- Max hit: Ranged/Powerful: 718
- Armour 0, Ward 0, Power rating 2,824, Protection rating 1,215
- Skill levels: Hitpoints 2800, Attack 1, Strength 1, Defence 99, Ranged 154, Magic 1
- Stances: Powerful (weight 1)
- Stats thô: Turn Interval: 3,800, Powerful Attack Bonus: 810, Ranged Strength Bonus: 203, Stab Defence Bonus: 734, Slash Defence Bonus: 272, Block Defence Bonus: 788, Crush Defence Bonus: 750, Accurate Defence Bonus: 865, Powerful Defence Bonus: 903, Long-Range Defence Bonus: 826, Empowered Defence Bonus: 926, Focused Defence Bonus: 938, Power rating (Normal Damage): 2,824, Protection rating (Normal Damage): 1,215
- Nơi xuất hiện: –
- Special attacks:
  - [Hemosurge](attacks.md#hemosurge) (35% mỗi lượt): 100% max hit; on-hit: Deep Wound (2 stack) → mục tiêu, Bleed → mục tiêu
  - [Thickened Blood](attacks.md#thickened-blood) (15% mỗi lượt): 100% normal damage; pre-hit: Thickened Blood (4 lượt) → bản thân
  - [Blood Torrent](attacks.md#blood-torrent) (30% mỗi lượt): 5× 60% normal damage (cách 450ms); on-hit: 50% Blinded (3 lượt) → mục tiêu, Bleed Weak → mục tiêu
  - [Blood Mortar](attacks.md#blood-mortar) (20% mỗi lượt): 2× 150% normal damage (cách 500ms); on-hit: Melding (99 lượt) → mục tiêu, Bleed → mục tiêu, Stun (1 lượt) → bản thân
- Passives:
  - **Malformed Blood Titan**: +30% of max hit as min hit; +1% Bleed lifesteal; +75% chance to ignore Stun; +75% chance to ignore Sleep; +75% chance to ignore Bleed; 25% gây Exposed (2 lượt) lên bản thân (khi đánh trúng); gây Malformed lên bản thân (đầu trận)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Malformed Blood Titan - Phase 3

- Combat lv **99**, HP **28,000**, tốc độ đánh 3.8s, damage type Normal, element Water
- Max hit: Magic/Empowered: 718
- Armour 0, Ward 25, Power rating 2,824, Protection rating 1,215
- Skill levels: Hitpoints 2800, Attack 1, Strength 1, Defence 99, Ranged 1, Magic 154
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 3,800, Empowered Attack Bonus: 674, Spell Max Hit: 405, Stab Defence Bonus: 980, Slash Defence Bonus: 942, Block Defence Bonus: 1,018, Crush Defence Bonus: 980, Accurate Defence Bonus: 294, Powerful Defence Bonus: 750, Long-Range Defence Bonus: 719, Empowered Defence Bonus: 903, Focused Defence Bonus: 915, Maximum Ward: 25, Power rating (Normal Damage): 2,824, Protection rating (Normal Damage): 1,215
- Nơi xuất hiện: –
- Special attacks:
  - [Hemosurge](attacks.md#hemosurge) (35% mỗi lượt): 100% max hit; on-hit: Deep Wound (2 stack) → mục tiêu, Bleed → mục tiêu
  - [Wall of Blood](attacks.md#wall-of-blood) (15% mỗi lượt): 100% normal damage; pre-hit: Wall of Blood (4 lượt) → bản thân
  - [Blood Torrent](attacks.md#blood-torrent) (30% mỗi lượt): 5× 60% normal damage (cách 450ms); on-hit: 50% Blinded (3 lượt) → mục tiêu, Bleed Weak → mục tiêu
  - [Rain of Blood](attacks.md#rain-of-blood) (20% mỗi lượt): 3× 100% normal damage (cách 350ms); on-hit: Melding (99 lượt) → mục tiêu, Bleed → mục tiêu, Exsanguinate → mục tiêu, Stun (1 lượt) → bản thân
- Passives:
  - **Malformed Blood Titan**: +30% of max hit as min hit; +1% Bleed lifesteal; +75% chance to ignore Stun; +75% chance to ignore Sleep; +75% chance to ignore Bleed; 25% gây Exposed (2 lượt) lên bản thân (khi đánh trúng); gây Malformed lên bản thân (đầu trận)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_

### Rassal

- Combat lv **99**, HP **25,000**, tốc độ đánh 2.8s, damage type Normal, element Water
- Max hit: Magic/Empowered: 610
- Armour 0, Ward 0, Power rating 2,824, Protection rating 1,215
- Skill levels: Hitpoints 2500, Attack 1, Strength 1, Defence 99, Ranged 1, Magic 154
- Stances: Empowered (weight 1)
- Stats thô: Turn Interval: 2,800, Empowered Attack Bonus: 561, Stab Defence Bonus: 980, Slash Defence Bonus: 942, Block Defence Bonus: 1,018, Crush Defence Bonus: 980, Accurate Defence Bonus: 711, Powerful Defence Bonus: 332, Long-Range Defence Bonus: 719, Empowered Defence Bonus: 903, Focused Defence Bonus: 915, Spell Max Hit: 344, Power rating (Normal Damage): 2,824, Protection rating (Normal Damage): 1,215
- Nơi xuất hiện: –
- Special attacks:
  - [Blood Puppet](attacks.md#blood-puppet) (40% mỗi lượt): 100% normal damage; on-hit: 20% Stun (2 lượt) → mục tiêu, 50% Ensnared (2 lượt) → mục tiêu, Melding (5 lượt) → mục tiêu
  - [Exsanguinate](attacks.md#exsanguinate) (35% mỗi lượt): 4× 100% normal damage (cách 600ms); on-hit: 50% Bleed → mục tiêu, 5% Deep Wound (1 stack) → mục tiêu, 50% Exsanguinate (1 stack) → mục tiêu
  - [Blood Drain](attacks.md#blood-drain) (25% mỗi lượt): 150% normal damage; pre-hit: Drain → bản thân; on-hit: Sleep (1 lượt) → mục tiêu, 70% Bleed → mục tiêu
- Passives:
  - **Crimson Eyes**: +1% Bleed lifesteal; +75% chance to ignore Stun; +75% chance to ignore Sleep; +75% chance to ignore Bleed; 15% gây Accurate (2 lượt) lên đối thủ (khi đánh trúng); 15% gây Evasive (2 lượt) lên đối thủ (khi đánh trúng); 15% gây Haste (2 lượt) lên đối thủ (khi đánh trúng)
- Tiền rơi: –
- Guaranteed drops: –
- Drop table: _(không có)_
