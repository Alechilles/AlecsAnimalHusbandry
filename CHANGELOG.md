# Changelog

## 5.1.0 - World Time Breeding - 2026-12-29

Needs Alec's Tamework 6.2.0 or newer.

- Breeding cooldowns and growth times in the breeding configs now count in-game minutes (Tamework's new `WORLD_TIME`), so 60 means one hour on the world clock. The numbers are 30 times larger to match, and breeding and growth take as long as before at Hytale's default day length.
- Growth now follows the length of the day, as breeding cooldowns already did: on a world with shorter days, babies grow up sooner. Aging times are still real minutes.
- If you changed breeding cooldowns, delays or growth times in `/tw config open` or an override file, multiply your numbers by 30. Otherwise they run 30 times faster than before. You can also set `Timing.Basis` back to `WORLD_TIME_SCALED`, but then every time in that config must use the old, smaller numbers.

## 5.0.3 - Beast Taming Feedback - 2026-12-24

- Beasts show their tranquilizer progress above their head. Each slice of the circle is one dart: bright slices still count, dark slices are darts you still need. A heart means the beast has enough tranquilizer but is still above 20% health. A green check means it is asleep and ready for its preferred food.
- Fixed tranquilized beasts healing back to full health while asleep, so they could no longer be tamed after a few seconds. Predators and all three dragons stop healing once they have enough tranquilizer, until it wears off.

## 5.0.2 - Memory Book Fixes - 2026-12-17

- Memories: the Fire Dragon, Arctic Fox and Raccoon have icons, and the Raccoon now has an entry. With Celly's Baby Animals, the Tetrabird Chick, Flamingo Chick, Fox Cub and Arctic Fox Cub have icons too.
- Memories: a tamed animal records the same memory as its wild kind, so an animal you only ever meet tamed (hatched, bred or bought) still fills its entry. Tamed animals add no entries of their own.
- Memories: dragons and flocking Pigeons use the normal Fire Dragon, Frost Dragon, Void Dragon and Pigeon entries instead of separate entries with no icon. A dragon memory recorded before this update has to be recorded again.
- Memories: the Void Dragon's spawned minions no longer make the vanilla Void Spawn memory unlock by standing near one (it needs a kill again), and the Cave Spider is back in the Predator category.

## 5.0.1 - Full Release for Update 8 - 2026-12-10

No changes from 5.0.0, which was a beta on CurseForge until Hytale 0.8 left pre-release. Use it with Tamework 6.0.1,
which fixes breeding cooldowns starting when no baby was born.

## 5.0.0 - Update 8 and Mounted Flight - 2026-12-08

Needs Hytale 0.8 (Update 8) and Alec's Tamework `>=6.0.0 <7.0.0`. Animal Husbandry 4.3.1 stays the version for Hytale 0.7.

- Flying a Fire, Frost or Void Dragon uses Tamework's mounted flight: you ride the real dragon instead of turning into it, with a follow camera and rebindable flight keys. Hold the Flightmaster's Talisman when you mount.
- The Rhino Toad and Magma Rhino Toad headbutts deal damage on Hytale 0.8, and the knockback of their tongue attacks and of Cave Rex, Fen Stalker, Snapdragon and Void Dragon minion attacks works as it did on Hytale 0.7.
- Attack knockback uses Hytale 0.8's knockback types. A target in front of the attacker is pushed as before; one off to the side can be pushed a little differently.
- Hytale 0.8 seats a rider on a point in the mount's model. The pack adds that point to the 24 rideable animal models that lack it, by shipping its own copy of each vanilla model. A pack that replaces the same models will conflict.

## 4.3.1 - Shearing Fix - 2026-11-30

Supports Hytale 0.6.7 and later in Update 6, and Hytale 0.7. Requires Alec's Tamework `>=5.10.0 <6.0`.

- Fixed tamed Skrill and Desert Chickens not dropping anything when sheared. Crude Shears work on them again.

## 4.3.0 - Companion Inspect - 2026-11-10

- Requires Alec's Tamework! 5.10.0 or newer.
- Tamed animals support Tamework's Companion Inspect: **Ride** and **Pet** are buttons on the panel. Riding from it does not need crouching. With Inspect chosen for F, F with an empty hand opens Companion Inspect instead of petting; use its **Pet** button.
- Reviving a dead tamed animal from the companion panel now costs 50 Life Essence. The essence is taken when you confirm the revive and given back if the revive fails. The 10-minute wait after death is unchanged.

## 4.2.0 - Wild Dragons Setting - 2026-10-29

Supports Hytale 0.6.7 and later in Update 6, and Hytale 0.7. Requires Alec's Tamework `>=5.7.0 <6.0`. Update both mods together.

- Added a Wild dragons setting under Mod Settings > Alec's Animal Husbandry > Mob Spawning in `/tw settings`, also available as `/tw modsetting set AH_WildDragons false`. Turning it off stops wild Frost Dragons from spawning, and the change applies without a restart. Dragons already in the world stay until they despawn normally.

## 4.1.1 - Wander and Water Fixes - 2026-10-22

Supports Hytale 0.6.7 and later in Update 6, and Hytale 0.7. Requires Alec's Tamework `>=5.4.0 <6.0`.

- Tamed animals no longer drift away while wandering. Their wander area now moves only when you take them out of Follow, Hold, or a move command, not every time they nap, eat, drink, flee, or fight, so they stay near where you told them to wander.
- When you tell a following animal to wander, its wander area now centers on where you stand, as long as you are within 16 blocks, instead of on the spot where it stopped.
- Tamed dragons now keep a wander area the same way: it moves to where they leave Follow, Hold, a move command, or being ridden, and to where you stand when they stop following you. Before, they always wandered back to where they were tamed or spawned.
- Tamed dragons that end up in water while idle, for example after landing in it, now walk back out toward their wander area instead of wading around in it.
- Tamed predators and small critters that wander into water walk back toward their wander area and no longer settle or sleep underwater. They can still breathe underwater, so they can reach water to drink and follow you through it.
- Tamed livestock and birds now follow you through water. They only run out of water when they are wandering, so stepping into water no longer drops them out of Follow, Hold, or a move command, or interrupts a trip to drink.

## 4.1.0 - Turning Animations and the Ghost Chicken - 2026-10-17

Supports Hytale 0.6.7 and later in Update 6, and Hytale 0.7. Requires Alec's Tamework `>=5.4.0 <6.0`. Update both mods together.

- Animals now step around when they turn on the spot, instead of spinning in place. Cows, calves, and pigs use the base game's unused turning animations, and every other tameable animal and the Frost Dragon get a new turning animation built from their own walk.
- Added the Ghost Chicken, an easter egg. On about one new moon in three it appears on top of a chicken coop: it floats about, blinks out of sight every so often, and vanishes when a player comes within 5 blocks. It is see-through and glows, fades away at dawn, and cannot be hurt.
- Wild Frost Dragons now cruise and soar while idle in flight and keep a level height against flying targets. In flight they wander up to 80 blocks from their home point.

## 4.0.2 - Hytale 0.7.0 Support and Creature Fixes - 2026-10-13

Supports Hytale 0.6.7 and later in Update 6, and Hytale 0.7.0. On Hytale 0.7.0, use Alec's Tamework 5.2.1 or later.

- Fixed servers on Hytale 0.7.0 shutting down at startup with a failed NPC validation for `Spider_Cave_Ambush`.
- Ambush Cave Spiders stand still while idle, as in the base game.
- Spiders and Cave Spiders now match their Update 7 stats and are afraid of torches. A spider keeps its distance while its target holds a torch and looks at it.
- Wild wolf packs take turns attacking again, as in the base game.
- Raised Eggzooka egg damage from 4 to 15.
- Tamework's Tranquilizer Dart Rifle and Tranquilizer Darts are now crafted at the Animal Husbandry Workbench instead of the Weapon Bench.
- Raccoons now keep walking while they sniff their way toward a held egg.
- Added Curious animations for Cactees, Geckos, Meerkats, Snails, Squirrels, and Magma Slugs, plus Idle and Alerted animations for Magma Slugs.
- Magma Rhino Toads and Magma Slugs are immune to fire again.
- Wild and tamed Skrill lay eggs again, as in the base game.
- Wild snails pause 8-12 seconds between wanders again, as in the base game.
- Restored base-game death particles: a medium burst for predators, flames for magma creatures, and bones for skeleton horses.

## 4.0.1 - Flute Shortcuts on Update 7 - 2026-10-09

- On Hytale Update 7, the E and R shortcuts on the Animal Control Flute and Combat Beast Flute keep working. The Update 7 client only sends those keys with a weapon in hand, so both flutes count as weapons there. Nothing changes on Update 6.

## 4.0.0 - Husbandry Workbench, Raccoons, and the Eggzooka - 2026-10-05

Requires Hytale 0.6.7 or later in Update 6 and Alec's Tamework `>=5.0.0 <6.0`. Update both mods together.

- Added the Animal Husbandry Workbench. Craft it at a basic Workbench with 6 wood trunks, 2 Light Leather, and 20 Plant Fiber.
- Moved every Animal Husbandry recipe from the Farming bench to the Animal Husbandry Workbench and removed their tier requirements. This covers both command flutes, the Soul Lantern, saddles, the Butcher's Knife, the Scarecrow, and the Flightmaster's Talisman.
- Tamework's herbivore feed, carnivore feed, and Feed Trough are now crafted at the Animal Husbandry Workbench too.
- Added the Raccoon. Raccoons spawn alone or in pairs in Zone 1 forests from evening to morning, sniff their way toward a player holding an egg, and beg once they get close.
- Raccoons can be tamed with eggs and support the full companion suite: needs, happiness, breeding, leveling, traits, talents, flute commands, Soul Lantern capture, and a portrait icon.
- Added the Eggzooka, an egg launcher dropped by Lil Cluck. Load it with eggs and fire. Eggs splat on walls, and a hit coats the target in yolk and drips yolk down a player's screen for five seconds.
- Lil Cluck now also drops 6-10 eggs.
- Added eating animations for about 30 animals that had none, including wolves, foxes, hyenas, sabertooth tigers, yetis, crocodiles, raptors, snakes, spiders, bats, ducks, and Frost Dragons.
- Added lie-down, sleep, and wake animations for Magma Slugs, and filled in missing lie-down and wake animations for Cactees and Frost Dragons.
- Wild Frost Dragons gained Icy Wind, a sustained gale they blow while hovering that pushes targets away.
- Frost Dragon ground breath now has a wind-up tell, commits to its starting aim, and leaves a line of lingering ice spikes that knock targets up.
- You can now pet a tamed Frost Dragon.
- Removed the cat animation patch that replaced the Alec's Cats model.

## 3.3.1 - Frost Dragon Boost Animations - 2026-10-03

Requires Hytale 0.6.7 or later in Update 6 and Alec's Tamework `>=4.3.0 <5.0`.

- Added a dedicated upward-boost animation for Frost Dragon avatar flight: the dragon rears upright and drives its wings down to launch upward. It replaces the reused Icy Wind animation.
- Added a forward-boost animation for Frost Dragon avatar flight: one hard wing stroke lunges the dragon forward and settles into the glide.

## 3.3.0 - Lil Cluck - 2026-09-28

Requires Hytale 0.6.7 or later in Update 6 and Alec's Tamework `>=4.3.0 <5.0`. Update both mods together.

- Added Lil Cluck, an easter-egg boss wearing sunglasses and a gold chain. Crouch-interact with your own tamed chick while holding a gold ingot to summon him. The ingot is consumed and the chick becomes a hostile boss.
- Fight pursuing peck combos, a charge that stuns him on wall impact, and marked egg volleys that burst or hatch attacking chicks. Hatchlings remain until killed, and egg volleys cannot repeat consecutively.
- At 75% health, Lil Cluck unlocks a leap toward your position with a jumpable feather-ring shockwave. At 50%, he unlocks a 10-second red laser with a one-second warning and limited turning speed.
- Nearby fighters see Lil Cluck's native boss health bar. He does not naturally regenerate health during combat.
- Wild and tamed beasts and Frost Dragons also stop naturally regenerating health while fighting; normal regeneration resumes after disengaging.
- Frost Dragons now spawn through distant Zone 3 mountain beacons, with one dragon per beacon, a 1-3 minute initial delay, and a 15-25 minute respawn cooldown.
- Frost Dragons now react to distant arrow hits and drop 4-6 Ice Essence when killed. Added an icon for their Chilled effect.

## 3.2.0 - Command Flute Badges - 2026-09-23

Requires Alec's Tamework `>=4.2.0 <5.0`.

- Added eight selectable color-and-shape icon badges for both command flutes,
  making individual flutes easier to tell apart.

## 3.1.0 - Animal Aging, Traits, and Companion Controls - 2026-09-19

Requires Alec's Tamework `>=4.1.0 <5.0`. Update both mods together.

- Added adult aging for livestock, neutral animals, and beasts, using Rune
  Husbandry's species timings where shared. Animals freeze at Prime by default;
  full aging and optional old-age death follow `/tw settings`.

- Added Appetite and Thirst Efficiency traits for livestock, plus Regrowth and
  Productivity for harvest livestock, using Rune Husbandry’s trait ranges.

- Both command flutes now use a 0.25-second command cooldown.
- Critical hunger and thirst reminders alternate every five seconds.
- Separated tame birds' ground and flight wander ranges and matched small-bird
  flight speeds to bluebirds.
- Centered the Butcher's Knife in its crafting preview.
- Refreshed companion controls and server preset guides for Tamework 4.1.0:
  owned animals appear automatically, selection is per flute, and groups are shared.
  Hardcore disables revives and recall teleportation and enables old-age death.

## 3.0.0 - Companion UI, Wild Herds, and Bird Formations - 2026-09-14

### New Tamework UI

These interface changes come from the accompanying Alec's Tamework update and
are part of the new experience for Animal Husbandry players. Update both mods together.

- Redesigned the command panel and target HUD with a charcoal theme, animal
  portraits, clearer health and care meters, and labeled action buttons.
- Added Linked, Nearby, and Owned views, including owned animals that are
  unloaded or stored. Available saved details remain visible as last-known values.
- Replaced the command wheel with a compact command-assignment sidebar, with
  color-coded group shortcuts and group selection on companion cards.
- Made breeding and harvest readiness easier to see, added care-based sorting,
  and refreshed settings, talent trees, and companion removal confirmations.

### Added

- Added effect descriptions to every Animal Husbandry trait tooltip, including
  the direction and amount of each effect.

- Added a Butcher's Knife with a custom cleaver model, hand-painted texture,
  and matching inventory icon. Craft it at a tier-1 Farmer's Workbench with
  2 Iron Bars and 2 Light Leather. Hold primary use for 0.8 seconds to cull
  an owned, tamed animal.
- Added default portraits for all supported animals and refreshed Aures/Celly
  skin variants with 2,410 curated icons. Capture items and companion panels
  share portraits that reflect supported appearance variants.
- Added Follow Close to both command flutes for the original follow behavior.
  Follow and non-combat Defend now use compact formations.
- Added coordinated wild herd travel for bison, deer, and livestock, with
  travel and rest phases, local grazing, and bison watering routines.
- Added larger, weighted herd sizes and species-specific flying bird flock sizes.
- Added species-specific flying formations, including duck chevrons, loose
  bluebird, crow, and raven flocks, and widely spaced hawks and vultures.
- Added extended circling (Kettle) episodes for birds, with individual flight
  variation and mixed orbit directions. Raptors roam independently between
  episodes; hawks and vultures also have glide animations.
- Added idle ground pecking for crows, pigeons, and small songbirds.

### Changed

- Chickens and desert chickens now drop 1-2 Light Feathers alongside their meat.

- Requires Alec's Tamework `>=4.0.0 <5.0`. Update both mods together.
- Completed in-game localization coverage for English, German, Spanish (Spain), French (France), French (Canada), and Brazilian Portuguese. All Animal Husbandry items, roles, talents, traits, commands, interactions, happiness labels, and equipment attachment labels now use translated language keys.
- Removed animal talent level gates; talent purchases still use talent points.
- Expanded wild flock leaders' home radius from 40 to 80 blocks on the ground
  and in flight, reducing frequent boundary turns.

### Fixed

- Fixed flock followers crowding the leader's touchdown point. Followers now
  land beneath their own approach positions.
- Fixed airborne birds nearly stopping while alerted to nearby targets.
- Fixed wild Frost Dragons missing from Tamework HUD lookup.

## 2.2.0 - Wild Flying Flocks - 2026-09-09

### Added

- Wild flying animals now coordinate takeoff, flight, landing, and escape as a
  flock. Followers stay near their leader and land around its touchdown area.
- Grounded birds watch unfamiliar players within 12 blocks and flee when they
  approach within 8 blocks without favorite food. Nearby danger alerts the flock.
- Showing favorite food nearby grants 30 seconds of trust. Putting the food away
  stops following and lets the animal wander calmly on the ground until trust
  expires or danger interrupts. Showing food again resumes its approach.

### Changed

- Wild flock leaders normally fly for 1–3 minutes and rest on the ground for
  45–90 seconds. Food, threats, and sleep can interrupt the cycle.
- Flock leaders use the same 40-block home area on the ground and in flight.
- Takeoff gains height before normal flight. Automatic landing searches ahead
  for a diagonal approach instead of selecting terrain directly underneath.
- Requires Alec's Tamework `>=3.4.5 <4.0`.

### Fixed

- Improved flight recovery around obstacles and follower movement near leaders.
- Prevented distant ground alerts from playing a flying animation in place.
- Prevented freshly landed flock followers from taking off again to approach
  nearby favorite food.
- Corrected aerial role parameters and state wiring that could prevent spawning.

## 2.1.10 - Beacon telemetry descriptor migration - 2026-09-01

### Changed

- Moved the passive telemetry descriptor to Beacon's `Server/Beacon/project.json` contract.
- Updated current Beacon link and `/beacon consent` command guidance.

## 2.1.9 - Saddle Patch Compatibility Hotfix - 2026-08-31

### Changed

- Required Alec's Tamework `>=3.4.0 <4.0`, which embeds Patchwork 1.4.0.
- Replaced each saddle patch pair with one root merge. Saddle attachment sets
  now merge correctly whether `RandomAttachmentSets` already exists or not.

## 2.1.8 - Frost Dragon Texture Cleanup Hotfix - 2026-08-31

### Changed

- Removed the duplicate Frost Dragon texture from the mod package. Both custom
  Frost Dragon models now use Hytale's vanilla texture with no visual change.

## 2.1.7 - Stable 0.6 Compatibility Hotfix - 2026-08-27

### Changed

- Expanded declared Hytale Server compatibility to `>=0.5.0 <0.7.0`.

## 2.1.6 - Tamework Compatibility Hotfix - 2026-08-24

### Changed

- Set the required Alec's Tamework version to `>=3.2.0 <4.0`.

### Fixed

- Removed unreleased Butcher's Knife assets that required unavailable Tamework
  code and could prevent Animal Husbandry from loading.

## 2.1.5 - Flightmaster's Talisman Crafting Hotfix - 2026-08-23

### Added

- Added a Tier 6 Farming Bench recipe for Tamework's Flightmaster's Talisman.
  The recipe uses 10 Gold Ingots and 3 Zephyr gems.

### Fixed

- Corrected the Flightmaster's Talisman crafting documentation.

## 2.1.4 - Wild Flying Animal Food Scan Hotfix - 2026-08-18

### Changed

- Wild flying animals no longer search for nearby hay blocks. They still seek
  dropped favorite items when configured to do so.

## 2.1.3 - Flightmaster's Talisman Mount Notice - 2026-08-11

### Added

- Added a floating notice when crouch-interacting with a Frost Dragon without
  a Flightmaster's Talisman.

## 2.1.2 - Frost Dragon Breeding Hotfix - 2026-08-11

### Fixed

- Fixed the Frost Dragon nearby-population limit blocking every two-parent
  breeding attempt. One pair can now produce offspring up to a local limit of four.

## 2.1.1 - Mosshorn Blanket Hotfix - 2026-08-10

### Fixed

- Disabled blanket equipment for Mosshorns and plain Mosshorns; their saddle
  equipment remains supported.
- Added missing frog name translations in every supported language.

## 2.1.0 - Command Flute Hotswaps and Companion Balance - 2026-08-08

### Added
- Added assignable command hotswaps to the Animal Control Flute and Combat
  Beast Flute.
- Added a flute-playing animation when either command flute is used.
- Added a Farming Bench recipe for Tamework's spawn-suppressing scarecrow using
  one Greater Essence of Life, ten Plant Fiber, and ten Wood.

### Changed
- Added explicit breeding times for livestock and neutral companion groups.
- Updated the required Alec's Tamework version to `>=3.1.0 <4.0`.

### Fixed
- Added a consistent Dragon Flute sound cue when command flutes toggle a
  companion's flight mode.
- Fixed supported companions failing to target hostile Void Grubs.
- Fixed the saddle model not appearing in the player's hand.

## 2.0.2 - Tranquilized Frost Dragon Hotfix - Unreleased

### Fixed

- Fixed tranquilized Frost Dragons remaining suspended in midair. They now
  immediately leave flight and fall to the ground.
- Fixed tranquilized Frost Dragons and predator companions leaving their sleep
  animation when hit again, including by zero-damage tranquilizer arrows.

## 2.0.1 - Saddle and Blanket Compatibility Hotfix - Unreleased

### Fixed
- Required both parents in an Animal Husbandry breeding pair to share the same
  owner, preventing offspring ownership from depending on parent scan order.
- Fixed saddles and blankets not being equippable because their Patchwork model
  patches targeted the document root. Equipment patches now preserve attachment
  sets supplied by compatible skin mods and initialize the set only when absent.
- Moved AH equipment to dedicated attachment slots so vanilla and third-party
  attachment sets (including the moose antler set) cannot block saddle or
  blanket application.

## 2.0.0 - Frost Dragon, Flying Companions, and Animal Equipment - 2026-08-06

### Added
- Added the Frost Dragon as a fully supported Beast companion. Frost Dragons prefer Frost Essence, can fight on the ground or in the air with bites, Frost Bolts, and Freezing Breath, and can be ridden with a custom AvatarFlight model, combat abilities, animations, audio, launch effects, and icy flight trails.
- Added full taming and husbandry support for 17 passive flying companions: bluebirds, sparrows, parrots, ravens, crows, green finches, woodpeckers, brown and snow owls, bats and ice bats, pigeons, ducks, archaeopteryxes, hawks, pterodactyls, and vultures. Their companion panel includes a persistent Ground/Flight toggle, and they automatically land for food, water, sleep, and breeding before resuming flight.
- Added a craftable `AH_Saddle` and owner-only equipment interactions for every mountable tamed animal. Saddles persist with the animal, provide a movement-speed bonus, and can be removed for a full refund.
- Added persistent blankets in all 20 full-wool colors for horses, deer and antelope, moose, mosshorns, and skeleton horses. Recoloring or removing a blanket refunds the previous wool block, and offspring do not inherit equipped saddles or blankets.
- Added petting interactions for tamed Beasts and critters, including happiness gain and species-appropriate reactions.
- Added shoulder riding through the bonded companion panel's `To Me` command for tamed frogs, geckos, meerkats, mice, squirrels, and every supported flying companion except pterodactyls and vultures.
- Added a special Canada blanket appearance for tamed moose named `Flash`.

### Changed
- Updated the required Alec's Tamework dependency to `3.x` and the Animal Husbandry manifest version to `2.0.0`.
- Gave all 32 native ground mounts species-tuned movement profiles, made tamed crocodiles mountable, and gave Tetrabird jumps a slower, glide-like descent.
- Migrated ground and flying follow, flying Hold, airborne transitions, and
  favorite-item pursuit to the shared Tamework 3.0 companion components while
  preserving Animal Husbandry's species-specific tuning.
- Autonomous flying companions now steer around nearby obstacles and return
  toward their owner or combat target when they wander beyond their configured
  range.
- Capped tamed Bluebird flight speed to keep its small-body movement stable.
- Equipment prompts now display the player's bound interaction key. Empty-hand removal prioritizes petting, then removes saddles before blankets, while returning the exact equipped item.

### Fixed
- Fixed flying-companion and Frost Dragon roles failing Hytale validation after
  the shared Tamework aerial-component migration.
- Prevented accidental owner hits from leaving tamed livestock and flying companions with hostile target memory that made them repeatedly flee from or attack their owner.
- Updated tamed livestock food thought bubbles to show each animal's actual preferred food.
- Replaced direct Zone 3 predator spawn-table overrides with local Patchwork patches, preserving compatibility with the base game and other mods while keeping Animal Husbandry's Arctic Fox and Frost Dragon spawn changes.
- Fixed Frost Dragons failing to use Aggressive aerial combat consistently and
  made player-hostile creatures recognize supported tamed Beasts and flying
  companions as opposing targets.
- Fixed Frost Dragon follow recovery failing to teleport because it selected
  the owner's occupied position; recovery now chooses a clear position beside
  the owner without changing Defend or Aggressive mode.
- Fixed aerial companion templates, command policies, and valid landing block
  sets that could prevent birds from following commands or completing flight
  transitions.
- Fixed Frost Dragons displaying the wrong food cue instead of Frost Essence.
- Fixed the Animal Control Flute, Combat Beast Flute, and saddle using incorrect
  icon or rarity presentation.

## 1.7.1 - Mountable Creatures and Telemetry Descriptor Hotfix - 2026-06-30

### Changed
- Made tamed crabs, emberwulfs, lobsters, scorpions, spiders, and cave spiders mountable, with mount anchor tuning for each supported role.
- Updated the telemetry descriptor to the current stats descriptor schema and removed dev endpoint overrides so Alec's Telemetry uses its default hosted endpoint.
- Updated release metadata for manifest version `1.7.1`.

## 1.7.0 - Food Profiles, Companion Inspection Polish, and Package Layout Fix - 2026-06-29

### Added
- Added explicit Tamework food profiles for animals using the neutral, beast, and critter templates, so HUD food displays and feeding logic use each animal's tame food as its preferred food and show compatible crafted feed options after taming.
- Added Arctic Fox localization coverage and a validation script to keep wild and tamed Arctic Fox role names aligned across supported languages.
- Added translated command-flute description guidance that tells players they can look at an animal to inspect it.

### Changed
- Updated food-item README and wiki guidance so crafted-feed happiness notes now point players to the command HUD's per-animal food profile details instead of describing a single generic-feed penalty.
- Updated release metadata for manifest version `1.7.0`.

### Fixed
- Locked deer role gender assignment so `Deer_Doe` resolves female and `Deer_Stag` resolves male before and after taming.
- Locked moose role gender assignment so `Moose_Cow` resolves female and `Moose_Bull` resolves male before and after taming.
- Added wild role coverage to AH breeding configs so untamed Tamework-supported animals can resolve gender before taming.
- Updated critter lure targeting to use player lock-on checks, improving critter response when players hold attractive taming items.
- Moved the telemetry project descriptor to `Server/Telemetry/project.json` to match Alec's Telemetry's updated descriptor lookup path.
- Fixed the release ZIP layout so server assets package under `Server/...` instead of `Server/Server/...`, restoring packaged item definitions such as the Animal Control Flute and Combat Beast Flute.

## 1.6.6 - Critter Needs Template Hotfix - 2026-06-22

### Changed
- Updated release metadata for manifest version `1.6.6`.

### Fixed
- Added the missing tamed critter needs-consume distance parameters to `AH_Template_Critter_Tamed` so direct critter role overrides for trough/source approach and maintain distances resolve through the shared template.

## 1.6.5 - Telemetry Stats and Dependency Alignment - 2026-06-18

### Added
- Added a telemetry consent icon and stats descriptor for Alec's Animal Husbandry so hosted usage summaries can be enabled through the shared consent flow.

### Changed
- Updated release metadata for manifest version `1.6.5`, Alec's Tamework `2.15.x`, Hytale `0.5.x`, and Modtale `0.5.3`.

### Fixed
- Fixed CurseForge release relationships so Alec's Coops and Alec's Nametags remain recommended optional integrations instead of required dependencies.
- Updated hosted telemetry stats routing to the current Alec telemetry ingest endpoint used by the shared rollout.

## 1.6.4 - Dependency Metadata Hotfix - 2026-06-16

### Changed
- Updated release metadata for manifest version `1.6.4`.
- Updated packaged README and CurseForge relationships so Alec's Tamework is the only required dependency, while Alec's Coops, Alec's Nametags, Celly's Baby Animals, and Celly's Wildlife Skins are recommended optional integrations.

### Fixed
- Added load-order metadata so Animal Husbandry loads before Celly's Baby Animals and Celly's Wildlife Skins when those optional mods are installed.

## 1.6.3 - Aerial Companion Alpha and Needs Fixes - 2026-06-16

### Added
- Added alpha support for aerial/bird companions, including Bluebird role coverage and shared aerial templates for flying follow, hold, and landing behavior.
- Added hunger and thirst thought-bubble cues for companions with low needs.

### Changed
- Updated aerial companions to use Tamework targeted landing and flying follow controls for command follow and hold modes.
- Updated release metadata for manifest version `1.6.3`.

### Fixed
- Tuned tamed companion food and water consume spacing per species size so animals stand closer to troughs while still allowing larger mobs enough room to complete consumption.
- Updated tamed livestock, critter, and predator needs seeking to run preflight scanners from idle or hold states, so animals only enter needs movement after Tamework confirms a reachable food or water target.
- Updated livestock hay/food-block seeking to use Tamework reachability preflight before entering movement, reducing cases where animals try to path to unreachable food blocks outside fences.
- Fixed tamed livestock hay seeking so cows, bison, and other companions can detect placed hay by exact block type even when the base blockset lookup does not resolve the hay block name.

### Known Issues
- Bird and aerial companion behavior is an alpha feature; flying follow, hold, and landing behavior may still need tuning, especially around confined spaces and long pathing transitions.

## 1.6.2 - Localization and Packaging Hotfix - 2026-06-09

### Added
- Added bundled French (France), French (Canada), and Brazilian Portuguese translations for Animal Husbandry items, Tamework config text, talents, traits, commands, interactions, and happiness labels.

### Changed
- Updated Animal Husbandry Tamework configs to use `server.lang` keys for player-facing talent, trait, command, interaction, and happiness text.
- Updated release metadata for Alec's Tamework `2.14.x`, Hytale `0.5.x`, Modtale `0.5.3`, and manifest version `1.6.2`.

### Fixed
- Fixed Windows-built release zips so packaged asset paths use game-compatible forward slashes, preventing zipped installs from hiding Animal Husbandry items such as the command flutes.
- Fixed the packaged Tamework dependency range so Animal Husbandry declares compatibility with the Tamework 2.14.x server build used by the latest package.

## 1.6.1 - Harvest Alarm and Asset Pack Hotfix - 2026-06-07

### Added
- Added a 256x256 in-game icon for the Animal Husbandry asset pack.

### Changed
- Updated livestock harvest templates to use Tamework harvest alarms and reset sensors, allowing harvest cooldown talents to scale reset timers without relying on base-game harvest alarms.
- Updated release metadata for Alec's Tamework `2.13.x`, Hytale `0.5.x`, Modtale `0.5.3`, and manifest version `1.6.1`.
- Added the asset pack icon to release packages and expanded optional CurseForge relationships for Alec's Cats and the MMO Taming Skill Pack.

## 1.6.0 - Companion Progression and Talent Trees - 2026-05-30

### Added
- Added Animal Husbandry leveling configs for all 92 checked-in tamed companion roles, split across harvest livestock, non-harvest livestock, neutral wildlife, critters, and combat Beasts.
- Added Animal Husbandry talent trees for all companion archetypes, with more talent options than available points and branching paths for conditioning, care, production, breeding, recovery, and combat specialization.
- Added utility talents for slower hunger/thirst decay, happiness gain, breeding cooldown, fertility, trait mutation chance, appearance mutation chance, harvest cooldown, revive cooldown, and restrained combat scaling.
- Added appearance mutation talent branches alongside trait mutation branches so players can opt into mutation-focused breeding paths without blocking the core breeding line.
- Added separate livestock progression and talent coverage for animals with harvest functionality versus livestock that cannot be harvested.
- Added carnivore and omnivore needs configs, with related feed-item and wiki updates for diet-specific companion care.

### Changed
- Tuned companion leveling around long-term but achievable goals: critters near 15 hours, neutral wildlife near 20 hours without combat, livestock near 30 hours, and Beasts near 30 hours when moderate combat use is included.
- Added 15-minute feed XP cooldowns and raised care/breeding/harvest XP values so regular care matters without letting repeated feed clicks dominate progression.
- Updated livestock harvest templates to use Tamework harvest alarms, allowing harvest cooldown talents to scale reset timers.
- Updated release metadata for Alec's Tamework `2.12.x`, Hytale `0.5.x`, and manifest version `1.6.0`.
- Updated README/wiki documentation to describe XP levels, passive talents, talent trees, traits, and progression config files as active systems.
- Updated taming reference and getting started wiki images to use Markdown image/link markup for cleaner rendering in feed tables and trough instructions.

### Fixed
- Fixed milk and other container-style harvest luck behavior so harvest bonuses can preserve the harvest cooldown instead of duplicating filled buckets.
- Fixed livestock harvest interactions so bucket/shears requirements route through the correct item-specific harvest checks.
- Fixed wolf combat spacing and retreat tuning so white and black wolves retain intended combat behavior after progression template changes.

## 1.5.2 - Soul Lantern Icons + Beast Collars + Update 5 Compatibility - 2026-05-26

### Added
- Added curated Soul Lantern icon coverage and generated icon assets for Animal Husbandry capture/spawn flows, including shared role groups, base-only entries, and Aures livestock variants.
- Added tamed beast collar appearance support for tamed hyenas, black wolves, and white wolves.
- Added German localization coverage.
- Added the Soul Lantern icon batch manifest and source fallback support for regenerating icon overrides.

### Changed
- Reworked Soul Lantern spawner icon override data to use grouped role icon entries with default icons instead of the oversized per-role generated matrix.
- Updated beast taming, breeding/growth, animal taming reference, and glowing purple mushroom spore wiki documentation.
- Updated CurseForge publishing to upload changelogs as HTML.
- Updated release metadata for Hytale server `0.5.0`, Alec's Tamework `2.11.x`, and manifest version `1.5.2`.

### Fixed
- Adjusted Soul Lantern icon framing and replaced the earlier generated icon matrix with curated outputs and batch fallback data.
- Removed tracked macOS metadata files from the release tree so they are not packaged.

## 1.5.1 - Companion Command Compatibility + Memory Book Cleanup - 2026-05-15

### Added
- Added Alec's Cats longhair, shorthair, and bobtail variants to Animal Husbandry command flute and Soul Lantern compatibility.
- Added Celly's Baby Animals as an optional CurseForge relationship for release publishing.
- Added demo server join information to the README.

### Changed
- Updated `manifest.json` version to `1.5.1`.
- Simplified Animal Taming and Beast Taming reference wiki tables for cleaner in-game documentation rendering.

### Fixed
- Tamed Animal Husbandry creatures no longer opt into memory-book category listings, reducing clutter from player-owned animals.
- Livestock mode cycling no longer competes with bucket and shears interactions when players are trying to collect milk, water, or harvestables.

## 1.5.0 - Demo Server Prep + Gendered Breeding Support - 2026-05-04

### Added
- Enabled gender-aware breeding across livestock, neutral, and beast breeding configs, with different-gender pairing required by default and explicit adult gender labels for deer and moose variants.
- Added `AH_Demo_*` spawn marker assets for manually placing Animal Husbandry demo tetrabirds, cows, bison, normal foxes, cave raptors, cave rexes, turkeys, grizzly bears, and black wolves.

### Changed
- Updated release metadata to `1.5.0` and aligned the required Alec's Tamework dependency to `2.9.x`.
- Refreshed the README with the current CurseForge HTML layout, demo server information, wiki shortcuts, item links, and supported-animal coverage.

### Fixed
- Tamed livestock, critter, and predator templates now refresh their leash point when settling into `Idle` or `Hold`, so leash and wander behavior anchor to the current area after command transitions.

## 1.4.4 - Baby Role Coverage + Neutral Breeding Fixes - 2026-04-27

### Added
- Added command and Soul Lantern support for Celly's baby animal roles, including fox cubs, Arctic fox cubs, flamingo chicks, and tetrabird chicks.
- Added an Animal Husbandry wiki custom theme stylesheet for the HytaleModding wiki surface.

### Changed
- Deer doe/stag and moose bull/cow breeding now use complementary adult-role family overrides so those paired variants can breed together and produce either adult role.
- Refreshed the README and Getting Started wiki copy around settings presets, companion care, commandable animals, and planned systems.
- Reworked wiki homepage routing to use the lowercase `index.md` import contract and updated internal links accordingly.
- Aligned README/wiki dependency guidance with the required Alec's Tamework `v2.8.x` dependency.
- Updated `manifest.json` version to `1.4.4`.

## 1.4.3 - Template ID Cleanup + Cat Command Compatibility - 2026-04-20

### Changed
- Renamed the shared Animal Husbandry role templates to the `AH_Template_*` scheme and rewired role/template references plus compatibility notes to match the new ids.
- Pet cats from Alec's Cats can now be linked and commanded with both the `Animal Control Flute` and `Combat Beast Flute`.
- Refreshed the README/wiki getting-started and feed-trough guides with expanded animal-management guidance, corrected screenshots, and broken-image cleanup.
- Updated `manifest.json` version to `1.4.3`.

### Fixed
- Tamed companions now clear their idle settle/sit posture before command-driven movement resumes, preventing sliding when follow/defend/move commands interrupt a resting idle animation.

## 1.4.2 - Arctic Fox Variant + Owner Retaliation Guard - 2026-04-13

### Added
- Added Arctic Fox as a tameable predator variant, including wild glacial/mountain spawns, tamed role support, custom model/texture assets, and full beast-side integration across interactions, needs, happiness, breeding, command items, soul lanterns, and traits.

### Fixed
- Fixed tamed combat companions retaliating against their owner after accidental hits during defend/combat flows or while waking from owner-caused damage.

### Changed
- Updated `manifest.json` version to `1.4.2`.

## 1.4.1 - Coop Fallback Restoration Hotfix - 2026-04-09

### Fixed
- Restored the temporary coop fallback assets (`Server/Farming/Coops/Coop_Chicken.json` and `Server/Tamework/Items/Coops/ACCoopChicken.json`) so coop flows remain stable when Alec's Coops is not enabled.

### Changed
- Updated `manifest.json` version to `1.4.1`.

## 1.4.0 - Multi-Food Feed Families + Timed Feed Happiness - 2026-04-08

### Added
- Added predator-specific needs/happiness config assets (`AHNeedsBeast`, `AHHappBeast`) so tamed predators can consume/use carnivore feed with dedicated impulse mappings.
- Added optional food classification parameters to tamed templates (`FoodFavorite`, `FoodGeneric`, `FoodPremium`) for role-driven feed impulse mapping without per-role config duplication.

### Changed
- Updated command item naming to **Animal Control Flute** (base) and **Combat Beast Flute** (upgrade), and aligned player-facing docs/localization.
- Updated command item progression recipes/bench tiers to the current design (`Animal Control Flute` on Farming Bench Tier 2, `Combat Beast Flute` on Farming Bench Tier 6 with Wild Wisteria log gate).
- Converted the base command item presentation from bag-style visuals/sounds to flute-style behavior and refreshed flute texture/icon differentiation between Animal Control and Combat Beast variants.
- Feed interactions now keep `AttractiveItemSet` as the baseline food family and also accept feed items by cohort (`Tw_Feed_Herbivore` for livestock/neutral/critter, `Tw_Feed_Carnivore` for predator).
- Passive needs consumption now includes feed items in container food ids (herbivore feed for default cohorts, carnivore feed for predator cohort).
- Happiness configs now use timed feed impulses (`HandFeedDurationMinutes`, `FeedImpulseDurationMinutes`) with param/item mappings so feed effects refresh instead of stacking.
- Enabled `HerbivoreFeed` and `CarnivoreFeed` asset-set toggles in `AHGlobal`.
- Expanded tamed livestock group matching for neutral/critter cohorts using wildcard suffixes and restored Mosshorn coverage in livestock interaction role lists.
- Removed the temporary coop fallback assets introduced in `1.3.4`.
- Updated release metadata to `1.4.0` and aligned required Alec's Tamework dependency to `2.8.x`.
- Rebalanced companion happiness around generic feed so baseline care remains below breeding readiness: generic feed impulses are now stronger negatives while active care boosts (hand-feed and pet) were tuned to let players push breeding readiness through intervention.
- Raised breeding happiness requirements from `70` to `80` across passive breeding configs and manual breed interaction gates for livestock, neutral, beast, and critter cohorts.
- Expanded wiki/README coverage for `1.4.0` command and care loops, including dedicated Feed Items + Feed Trough pages, generic-feed happiness penalty notes, and Wisteria-gated Combat Beast Flute progression guidance.

## 1.3.4 - Temporary Coop Fallback Packaging - 2026-04-03

### Added
- Added temporary coop fallback assets directly in Animal Husbandry (`Server/Farming/Coops/Coop_Chicken.json` and `Server/Tamework/Items/Coops/ACCoopChicken.json`) so coop worlds remain stable when Alec's Coops is not enabled.

### Changed
- Updated fallback coop item config priority strategy so Alec's Coops can override Animal Husbandry when both are enabled.
- Updated `manifest.json` version to `1.3.4`.

## 1.3.3 - Tamework Config ID Refactor - 2026-04-02

### Changed
- Renamed Animal Husbandry Tamework config assets to concise `AH*` ids/file names across interactions, breeding, companion, global, happiness, needs, traits, command item, and soul-lantern spawner config files.
- Rewired wild/tamed role assets and shared templates to remove legacy `TwInteractionConfig_*` references and run the Tamework interaction flow through the renamed config assets.
- Updated `manifest.json` version to `1.3.3`.

## 1.3.2 - Alec's Cats Soul Lantern Compatibility + Update 4 Compatibility Cleanup - 2026-03-26

### Added
- Added Soul Lantern capture/spawner support for Alec's Cats roles in `AnimalHusbandry_Soul_Lantern`.

### Changed
- Removed the Animal Husbandry coop override assets (`Coop_Chicken` and `TwCoopConfig_AnimalHusbandry_Coop_Chicken`) now that they are no longer needed.
- Updated release metadata compatibility to `ServerVersion`/`gameVersions` `2026.03.26-89796e57b`.
- Updated `manifest.json` version to `1.3.2`.
- Refreshed dependency install documentation links in the wiki.

### Fixed
- Removed `NextTargetRange` from `AH_Template_Predator` because it no longer exists on the base-game component.
- Increased throw-speed values in shared livestock/neutral templates to satisfy current minimum throw-speed requirements.

## 1.3.1 - Aures Spawner Icons + Neutral Needs Consolidation - 2026-03-24

### Added
- Added Animal Husbandry soul-lantern icon override coverage for Aures livestock/companion variants by wiring attachment-driven generated icon mappings in `AnimalHusbandry_Soul_Lantern`.
- Added animation override hooks across animal and predator role assets to align role animation behavior with current template wiring.

### Changed
- Consolidated neutral-animal needs handling into `TwNeedsConfig_AnimalHusbandry` and removed the separate `TwNeedsConfig_AnimalHusbandry_Neutral` split.
- Updated livestock command-bag item + ingredient visuals to align with base `Tool_Feedbag` presentation.
- Refreshed README/wiki navigation structure and links (index/frontmatter layout updates and current wiki slugs).

### Fixed
- Fixed Tetrabird preferred-food wiring so wild and tamed Tetrabird roles now point to the intended berry-based attractive item + particle set.

## 1.3.0 - Neutral/Critter Cohort Expansion - 2026-03-19

### Added
- Added Animal Husbandry integration for the remaining AH_Template_Animal_Neutral base-game roles by introducing wild override + Tamed_ role pairs for Antelope, Armadillo, Crab, Deer_Doe, Deer_Stag, Flamingo, Hatworm, Horse_Skeleton, Horse_Skeleton_Armored, Lizard_Sand, Lobster, Moose_Bull, Moose_Cow, Penguin, Spark_Living, Tetrabird, Tortoise, and Trillodon.
- Added Animal Husbandry integration for the passive critter/cactee cohort via wild override + Tamed_ role pairs for Cactee, Frog_Blue, Frog_Green, Frog_Orange, Gecko, Meerkat, Mouse, Squirrel, Snail_Frost, and Snail_Magma.

### Changed
- Wired the new neutral-role cohort into Animal Husbandry Tamework role allowlists/config coverage (interaction, traits, companion, needs, happiness, breeding, command bag, and soul lantern capture/spawn lists) plus AH_Livestock_Tamed membership.
- Extended the same allowlist/config coverage to the passive critter/cactee cohort (critter interaction config, traits, companion, needs, happiness, breeding, command bag, soul lantern capture/spawn, and AH_Livestock_Tamed group membership).
- Passive critter/cactee roles now use dedicated critter templates (`AH_Template_Animal_Critter`, `AH_Template_Critter_Tamed`) and a slimmed interaction config (`TwInteractionConfig_AnimalHusbandry_Critter`) focused on tame/feed/breed/mode-cycle.
- Split that neutral cohort into a dedicated Tamework config set (`TwInteractionConfig_AnimalHusbandry_Neutral`, `TwCompanionConfig_AnimalHusbandry_Neutral`, `TwNeedsConfig_AnimalHusbandry_Neutral`, `TwHappinessConfig_AnimalHusbandry_Neutral`, `TwTraitConfig_AnimalHusbandry_Neutral`, `TwBreedingConfig_AnimalHusbandry_Neutral`) and rewired neutral roles to use the neutral interaction config id.
- Spark Living now uses shared Tamework `Want_Food_Charcoal` thought-bubble particles (blank thought cloud + base-game charcoal icon).
- Enabled mounting support for selected neutral `Tamed_` roles (`Horse_Skeleton`, `Horse_Skeleton_Armored`, `Moose_Bull`, `Moose_Cow`, `Trillodon`, `Deer_Stag`, `Antelope`, `Tetrabird`, `Tortoise`) with per-role mount anchor offsets.

## 1.2.0 - Companion Mounting + Interaction Reliability - 2026-03-16
### Added
- Added mounting support for select larger tamed companions, including bison, mosshorns, wolves, grizzly and polar bears, sabertooths, snow leopards, cave raptors, and cave rexes.

### Fixed
- Fixed `AH_Template_Predator_Tamed` so predator interaction prompts/actions forward the configured Tamework interaction inputs, restoring crouch-mount prompts and mount execution for predator companions marked as mountable.
- Restored livestock harvest interactions to require configured harvest interaction context in the shared Animal Husbandry Tamework interaction config.

## 1.1.2 - Livestock Spawn Compatibility Hotfix - 2026-03-16
### Fixed
- Added missing NPC group assets for `AH_Livestock_Tamed` and `AH_Predator_Tamed` so custom attitude groups resolve during startup on current builds.
- Updated `AH_Predator_Tamed` to use wildcard predator role patterns so current builds resolve the tamed predator group without TagSet member warnings.
- Updated wild livestock role overrides to expose tame parameters locally (`IsTameable`, `TameRoleChange`, `InteractionConfigId`) so `AH_Template_Animal_Neutral` children no longer fail asset validation with private-parameter errors.
- Added explicit wild `Mosshorn` and `Mosshorn_Plain` role overrides with local tame parameters so those base-game livestock roles follow the same current-build compatibility rules.

### Changed
- Clarified wiki guidance for manual breeding so players know crouch-feeding with preferred food can trigger breeding immediately when normal breeding gates are met.

## 1.1.1 - Tranquilizer Asset Sets Hotfix - 2026-03-15
### Added
- Added `TwGlobalConfig_AnimalHusbandry` to explicitly enable Alec's Tamework tranquilizer asset sets so the tranquilizer potion, arrows, and shortbow are available when Animal Husbandry is installed.

### Changed
- Refreshed README links to use the current CurseForge URL and cleaner wiki index labels.

## 1.1.0 - Beast Taming Expansion + Command Flute - 2026-03-14
### Added
- Added first-pass Beast role coverage by overriding all vanilla Beast roles (`AH_Template_Predator` lineage) in Animal Husbandry.
- Added `Tamed_` Beast role variants for all supported Beast roles, currently wired to `AH_Template_Predator_Tamed`.
- Added `AH_Template_Predator_Tamed` by copying `Template_Cat_Pet` from Alec's Cats for Beast-tamed behavior.
- Added Beast-compatible Soul Lantern spawner support (`AnimalHusbandry_Soul_Lantern` + filled variant + spawner config) with Animal Husbandry-specific localization and icon.
- Added a new Animal Husbandry wiki item page for Nametag usage and integration context.

### Changed
- Wild Beast role overrides now include taming + interaction wiring (`IsTameable`, `TameRoleChange`, `InteractionConfigId`).
- Added a `AH_Template_Predator` override with Tamework interaction support so Beast tame flows can execute at template level.
- Added missing Beast/command parameter definitions to `AH_Template_Predator_Tamed` so tamed Beast role fields (for example `Tamed_Wolf_Black`) resolve cleanly.
- Added `TargetRange` and `CombatFleeIfTooCloseDistance` parameter definitions to `AH_Template_Predator_Tamed` to fix runtime parameter-resolution errors (for example `Tamed_Bear_Grizzly`).
- Added dedicated Beast interaction config `TwInteractionConfig_AnimalHusbandry_Predator` and wired Beast roles to it.
- Beast taming now requires the target NPC to be below 20% health (`NpcHealthPercent` with `LessThan 20.0`).
- Updated Animal Husbandry interaction and command-role allowlists to include the new Beast role variants.
- Added tamed Beast role coverage to `Needs`, `Happiness`, `Breeding`, and `Companion` config role-id lists.
- `AH_Template_Livestock` sleep wake routing now preserves sleep origin: wake returns to `Idle` when sleep started from idle/follow, and returns to `Hold` when sleep started from hold.
- Exposed `IsTameable`, `TameRoleChange`, and `InteractionConfigId` as parameters in chained Beast base roles (`Bear_Grizzly`, `Snake_Marsh`, `Spider`) so child variants can override tame settings without parameter visibility errors.
- `TwInteractionConfig_AnimalHusbandry_Predator` role allowlist now contains only Beast and tamed-Beast roles (livestock role IDs removed).
- `TwInteractionConfig_AnimalHusbandry` role allowlist now excludes Beast and tamed-Beast roles so Beast handling is isolated to the dedicated Beast interaction config.
- Beast taming now additionally requires `Sleep.Tranquilized`; `AH_Template_Predator` now forces tranquilized Beasts into `Sleep.Tranquilized` while `Tw_Status_Tranquilized` is active and wakes them when the effect ends.
- Added `TranquilizerSleepThresholdSeconds` to `AH_Template_Predator` so per-role tuning can require longer remaining tranquilizer duration (supporting higher-hit tranquilizer thresholds through effect-duration stacking).
- Added `TranquilizerSleepHealthRange` to `AH_Template_Predator` and gated tranquilizer-forced sleep by health ratio (default `[0, 0.2]`, so Beasts only fall asleep at 20% health or lower unless overridden per role).
- Tranquilizer sleep threshold behavior in `AH_Template_Predator` now latches eligibility while the effect is active: once the duration threshold is met, dropping health into `TranquilizerSleepHealthRange` will trigger sleep without requiring an additional tranquilizer hit.
- Updated Beast tamed template spawner item bindings to use Animal Husbandry Soul Lantern IDs instead of cat-specific spawner IDs.
- Updated command-item crafting quality/bench presentation for command bag and Beast command flute (`Uncommon`/`Rare`, Farmer's Workbench tier 2 for flute recipe).
- Expanded wiki index pages to include Nametag under companion utility and item navigation.

## 1.0.3 - UpdateChecker + Art/Docs Refresh - 2026-03-11
### Added
- Added CurseForge update-check metadata in `manifest.json` (`UpdateChecker.CurseForge = 1480275`) so supported clients can detect newer versions.

### Changed
- Updated `manifest.json` version to `1.0.3`.
- Refreshed README shields/badges and added a Hytame recommendation section in the docs.
- Updated `Common/Items/AnimalHusbandry/Shakuhachi.bbmodel` with the latest in-progress model changes.

## 1.0.2 - 2026-03-08
### Added
- New "no-correct-food" tame hint interaction that shows preferred-food thought-bubble particles (`AttractiveItemSetParticles`) instead of silently failing.
- Added Animal Husbandry-themed command item art/model assets.

### Changed
- Updated `manifest.json` version to `1.0.2`.
- Animal Husbandry command bag recipe moved to the Farmer's Workbench and aligned to feed-bag-style ingredient expectations.
- README onboarding and feature sections expanded for clearer player-facing setup and gameplay flow.

### Fixed
- Tame interaction gating now correctly applies untamed-only checks (`IsNotTamed`), so already-tamed livestock no longer show unusable tame prompts.

## 1.0.1 - 2026-03-07
### Fixed
- Added missing files for `AnimalHusbandry_Command_Item`.

## 1.0.0 - 2026-03-07
### Added
- Full livestock integration baseline for Animal Husbandry role coverage.
- Tamework interaction config coverage for wild + tamed livestock role ids.
- Traits config coverage for wild + tamed livestock role ids.
- Pet custom interaction bridge via `TriggerNpcHook` (`TwHook_Pet`) with hook-driven NPC effects in `AH_Template_Livestock`.
- Tamework coop integration config for `Coop_Chicken` with companion-aware intake policy.
- Dedicated Animal Husbandry command bag item + recipe with a livestock role allowlist command config.
- Release prep docs: final-state integration reference + V1 test checklist.

### Changed
- `manifest.json` version bumped to `1.0.0`.
- `manifest.json` server version identifier normalized to lowercase format.
- `AH_Template_Animal_Neutral` and `AH_Template_Livestock` now use interaction-config-first behavior for overlapping interaction pathways.
- `AH_Template_Livestock` command/needs/breeding/flock bridge behavior aligned to the current Tamework-based V1 design.
- Tamed livestock role arrays normalized for tamed-family flock membership behavior.
- `Coop_Chicken` override now accepts tamed chicken-family role variants while keeping vanilla wild auto-capture parity.
- Breeding cadence tuned for V1 with shorter base breeding cooldown and family-specific growth durations.

### Fixed
- Follow teleport reliability and seekfood player-follow stability through finalized component wiring.
- Parent/newborn flock continuity for tamed livestock family roles.


## 0.1.0 - 2026-03-01
### Added
- Initial project scaffold for Alec's Animal Husbandry.
- Base mod metadata (`manifest.json`) with dependency on Alec's Tamework `2.2.x`.
- Starter documentation (`README.md`, `CHANGELOG.md`).
- Starter language pack scaffold (`Server/Languages/en-US/server.lang`).
- Disabled starter Tamework config stubs for livestock interactions, happiness, breeding, and traits.



