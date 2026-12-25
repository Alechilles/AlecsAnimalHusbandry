---
title: "Leveling and Experience Guide"
order: 8
published: true
draft: false
---
# Leveling and Experience Guide

Parent: [Gameplay Guides Index](/mod/alecs-animal-husbandry/gameplay-guides-index) | [Home](/mod/alecs-animal-husbandry/)

Every tamed animal has a level. It earns XP from a short, fixed list of actions,
and each level gives it a small stat bonus and one talent point.

## The Short Version
There are only four ways to earn XP:

1. **Feeding.** The animal is fed by hand, or eats or drinks on its own from a trough.
2. **Harvesting.** You collect its product (wool, milk, eggs, and so on).
3. **Breeding.** It becomes a parent.
4. **Combat.** It deals or takes damage in a real fight.

Not every animal can use all four. Which ones count depends on the animal's group:

| Group | Feeding | Harvesting | Breeding | Combat |
|---|:---:|:---:|:---:|:---:|
| Harvest livestock | Yes | Yes | Yes | No |
| Other livestock | Yes | No | Yes | No |
| Neutral wildlife and birds | Yes | No | Yes | A little |
| Critters | Yes | No | Yes | No |
| Beasts | Yes | A little | Yes | Yes (main source) |

Nothing else gives XP. Petting, riding, following you, and time spent standing
around do not level an animal.

## Which Group Is My Animal In?
- **Harvest livestock:** chickens, desert chickens, cows, sheep, skrills, and mosshorns.
- **Other livestock:** bison, boars, bunnies, rabbits, camels, goats, horses, mouflons, pigs, wild pigs, rams, turkeys, and warthogs.
- **Neutral wildlife and birds:** antelopes, armadillos, raccoons, cactees, deer, moose, flamingos, penguins, tortoises, trillodons, hatworms, sand lizards, skeleton horses, living sparks, and all tameable flying animals (sparrows, parrots, owls, bats, hawks, pterodactyls, and the rest).
- **Critters:** crabs, lobsters, frogs, geckos, meerkats, mice, snails, and squirrels.
- **Beasts:** bears, wolves, foxes, hyenas, big cats, crocodiles, raptors, rexes, snakes, spiders, scorpions, toads, yetis, dragons, and other predators tamed with tranquilizers.

Babies are in the same group as their adults and earn XP the same way.

## XP Per Action
| Action | Harvest livestock | Other livestock | Neutral | Critters | Beasts |
|---|---:|---:|---:|---:|---:|
| Feeding (once per 15 minutes) | 20 | 20 | 18 | 12 | 16 |
| Harvest | 35 | - | - | - | 4 |
| Breeding (each parent) | 130 | 130 | 120 | 45 | 165 |
| Damage dealt (per point) | - | - | 0.1 | - | 0.35 |
| Damage taken (per point) | - | - | 0.04 | - | 0.12 |

### Feeding
- Counts when you feed the animal by hand and when it eats or drinks by itself from a trough or other source.
- Each animal can earn feeding XP **once every 15 minutes**. Extra food in that window still fills hunger but gives no XP.
- A stocked [Feed Trough](/mod/alecs-animal-husbandry/feed-trough) levels a whole pen slowly with no work from you.

### Harvesting
- Each successful harvest that produces items gives XP. There is no cooldown beyond the animal's normal regrowth timer.
- This is the fastest steady XP for harvest livestock, so shear, milk, and collect whenever the animal is ready.

### Breeding
- Both parents earn XP when the baby is born, not when the pair starts courting.
- This is the largest single reward for every group. See the [Breeding and Growth Guide](/mod/alecs-animal-husbandry/breeding-and-growth-guide).

### Combat
- XP scales with damage: the harder the hit, the more XP.
- Hits under 2 damage give nothing.
- Fights against players give nothing.
- Fights between two animals with the same owner give nothing, so you cannot farm XP by making your own animals spar.
- Example: a Beast that deals 40 damage and takes 20 in a fight earns about 16 XP (14 dealt + 2.4 taken).

## How Much XP a Level Costs
Each level costs a little more than the one before it.

| Group | Max level | First level-up | Last level-up | Total to max |
|---|---:|---:|---:|---:|
| Harvest and other livestock | 25 | 125 XP | about 590 XP | about 7,300 XP |
| Neutral wildlife and birds | 25 | 88 XP | about 340 XP | about 4,500 XP |
| Critters | 20 | 70 XP | about 100 XP | about 1,600 XP |
| Beasts | 30 | 140 XP | about 1,560 XP | about 17,400 XP |

Example: a new sheep needs 125 XP for level 2. That is one birth (130 XP), or
four shearings (140 XP), or seven feedings spread over about two hours (140 XP).

## What a Level Gives
Each level above 1 adds a small permanent bonus and **1 talent point**.

| Group | Bonus per level |
|---|---|
| Harvest livestock | +0.4% max health, +0.1% move speed, +0.3% bonus harvest drop chance |
| Other livestock | +0.4% max health, +0.1% move speed |
| Neutral wildlife and birds | +0.4% max health, +0.15% move speed, +0.2% damage |
| Critters | +0.3% max health, +0.15% move speed |
| Beasts | +0.6% max health, +0.4% damage, +0.1% move speed |

Spend talent points from the **Talents** button on the animal's card in the
command panel. Talents are passive bonuses such as more health, slower hunger,
better harvests, or more reliable breeding.

## Where to See Level and XP
- The animal's card in the command panel shows its level.
- The Talents page shows the exact numbers, for example `Level 6 - XP 60/164`.
- The target HUD shows the level of the animal you are looking at.

## Why Is My Animal Not Gaining XP?
1. It is not tamed. Wild animals never earn XP.
2. It was fed less than 15 minutes ago.
3. Its group does not use that action (see the first table). A pig has no harvest, and a cow earns nothing from fighting.
4. It is already at max level.
5. The server turned leveling off. An administrator can check **Enable Leveling System** in `/tw settings`.
6. The server uses custom values. Server owners can change every number on this page, see [Config Reference (Configuration)](/mod/alecs-animal-husbandry/config-reference-configuration).

## Related Pages
- [Traits and Stats Guide](/mod/alecs-animal-husbandry/traits-and-stats-guide)
- [Happiness and Needs Guide](/mod/alecs-animal-husbandry/happiness-and-needs-guide)
- [Animal Taming Reference](/mod/alecs-animal-husbandry/animal-taming-reference)
