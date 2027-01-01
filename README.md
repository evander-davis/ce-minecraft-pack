# C&E 1.21.1 packwiz pack

This directory is the source of truth for C&E 1.21.1. It was initially imported from the CurseForge export `C&E 1.21.1-1.2.0.zip`; the current version is declared in `pack.toml`.

The pack uses CurseForge metadata for publicly hosted dependencies and serves the C&E-specific compatibility JARs directly with the pack. The live CurseForge instance is not used as pack source.

## Updating to 1.4.30

Keep your existing Prism instance. Before your first launch, close Minecraft and select **Edit → Version → NeoForge → Change version** in Prism. Select **21.1.268** for Minecraft **1.21.1** and use Java 21. The usual pre-launch step updates mods and shared settings. A new import is only needed for a new installation. The Windows starter is available from [Releases](https://github.com/evander-davis/ce-minecraft-pack/releases).

### Augment changes in 1.4.30

- **Quick Strikes** and **Precision** go in your main-hand weapon. A two-socket weapon can hold both. Two ranks of the same family cannot share a weapon. Quick Strikes boosts attack speed in melee and draw speed on a bow or crossbow. Precision adds up to 25 percentage points of critical chance.
- **Long Strike** goes on melee weapons only. **Strength IV** now requires a tier 10 sword or all-in-one tool (AIOT) and four Ouranium Essence in its infusion recipe. It still adds 40 damage.
- **Force** stays on armor and adds 4, 6 or 10 damage per piece, up to 40 total. **Lifesteal** still stacks to 32% on four pieces. **Reach** works even when your hand is empty.
- **Regeneration** heals 0.5 to 2.5 hearts per piece every two seconds. One, two, three and four pieces split that total into one, two, three and five heals respectively. Four Regeneration V pieces heal 4 HP every eight ticks, averaging five hearts per second at 20 TPS.
- Each augment's icons show the gear types it fits. If an older socket is marked inactive, take the augment out at a Tinkering Table and put it on compatible gear. Existing items keep their augments until you remove them.

### Augmenting equipment

- At either Apotheosis Augmenting Table, select an affix to view its effect. Hover for the full description and button costs. Scroll the list or use the arrows to see more.
- Craft the **Ascendant Augmenting Table** with a standard Augmenting Table in the center, Netherite Ingots on the left and right, and **God-Fused Pearls** above and below. Leave the corners empty.
- Select **Reroll...** to browse replacements. **Choose** changes only the selected affix for two Sigils of Enhancement and 223,190 XP points. The replacement's strength is rolled. **Random** keeps the usual one-sigil cost and 111,595 XP price. Upgrading a roll still works at both tables.
- The Raven Enchanting Table shows live percentages for Eterna, Quanta and Arcana. All three scales run to 100. Your Eterna limit still applies.

### Augment recipes and compatibility

Use the Infusion Altar with the previous rank in the center, four of the listed tier’s essences, and two of each catalyst. Start each new family with an Unattuned Augment. Install the result at a Tinkering Table.

Tier 6 uses Insanium, 7 Ornium, 8 Lightium, 9 Tornium and 10 Ouranium. A weapon is a socketable sword, AIOT, sickle, scythe, bow or crossbow. Melee excludes bows and crossbows. The pack classifies axes and paxels as tools. Armor bonuses add across pieces, even when ranks differ. The strongest rank per family counts on each armor piece. Flight and other on/off abilities stay single.

| Augment | Fits | Equipment tiers | Bonus per item | Infusion catalysts (two each) |
|---|---|---|---|---|
| Regeneration I–V | Armor | 6 / 7 / 8 / 9 / 10 | Restores 0.5 / 1 / 1.5 / 2 / 2.5 hearts every 2 seconds. | Ghast Tear and Golden Apple |
| Health Boost VI–X | Armor | 6 / 7 / 8 / 9 / 10 | +12 / 14 / 16 / 18 / 20 maximum hearts. | Glistering Melon Slice and Golden Apple |
| Absorption VI–X | Armor | 6 / 7 / 8 / 9 / 10 | Grants 12 / 14 / 16 / 18 / 20 golden hearts every 8 minutes. | Gold Block and Golden Apple |
| Luck IV–VIII | Armor | 6 / 7 / 8 / 9 / 10 | +4 / 5 / 6 / 7 / 8 Luck. | Rabbit’s Foot and Emerald Block |
| Reach I–III | Armor | 6 / 8 / 10 | +1 / 2 / 3 blocks of interaction range. | Ender Pearl and Piston |
| Long Strike I–II | Melee weapon | 7 / 9 | +0.5 / 1 blocks of melee reach. | Blaze Rod and Ender Eye |
| Quick Strikes I–V | Weapon | 6 / 7 / 8 / 9 / 10 | +10 / 20 / 30 / 40 / 50% attack speed or bow draw speed. | Sugar and Diamond Sword |
| Force I–III | Armor | 6 / 8 / 10 | +4 / 6 / 10 melee damage. | Blaze Powder and Diamond Axe |
| Spell Power I–III | Armor | 6 / 8 / 10 | +5 / 10 / 15% spell power. | Arcane Essence and Amethyst Cluster |
| Mana Reserve I–V | Armor | 6 / 7 / 8 / 9 / 10 | +50 / 100 / 150 / 200 / 250 maximum mana. | Arcane Essence and Lapis Block |
| Mana Flow I–V | Armor | 6 / 7 / 8 / 9 / 10 | +10 / 20 / 30 / 40 / 50% mana regeneration. | Arcane Essence and Prismarine Crystals |
| Quick Casting I–II | Armor | 7 / 9 | +10 / 20% cast time reduction. | Arcane Essence and Clock |
| Arcane Ward I–II | Armor | 7 / 9 | +5 / 10% spell resistance. | Arcane Essence and Obsidian |
| Anchor I–III | Armor | 6 / 8 / 10 | +20 / 40 / 60% knockback resistance. | Anvil and Chain |
| Deep Diver I–III | Armor | 6 / 8 / 10 | +25 / 50 / 75% swim speed. | Nautilus Shell and Heart of the Sea |
| Precision I–V | Weapon | 6 / 7 / 8 / 9 / 10 | +5 / 10 / 15 / 20 / 25 percentage points of critical chance. | Spectral Arrow and Spyglass |
| Lifesteal I–II | Armor | 8 / 10 | Heal 4 / 8% of melee damage dealt. | Blood Rune and Ghast Tear |
| Second Wind | Armor | 10 | Survive with 4 hearts, +2 per extra piece. 5 min cooldown. | Totem of Undying and Nether Star |
| Strength IV | Sword or AIOT | 10 | +40 main-hand sword damage. | Quartz Block and Diamond Sword |

Knockback resistance stops at 100% in Minecraft. Iron’s Spells applies its normal casting formula. Absorption uses its existing recharge timer. Second Wind has a shared five-minute cooldown and respects damage that bypasses invulnerability.

## Changes in 1.4.28

- In AE2 Crafting and Pattern Encoding Terminals, use the Polymorph button near the output to choose between recipes that match the same ingredients. The button appears only for conflicts. Almost Unified still handles material unification.
- Respawning no longer gives a Modern Industrialization guidebook or a Gravestone obituary. New players still receive their first guidebook. Graves still work.

## Factory changes in 1.4.27

- Speed, Energy and Chemical upgrades now cap at 16 each on supported Mekanism machines. Each tier multiplies the previous effect by about 1.334. Eight give 10× and sixteen give 100×. Machines still have physical limits such as available ingredients, whole ticks and output space.
- Install one **Stack Upgrade** alongside ordinary upgrades in an item-processing machine or factory. Each active lane processes as many complete recipes as its inputs and available space allow. Each active lane costs 50× its normal power per tick, even for a partial batch. Item inputs stay at one stack and item outputs hold eight. Drain each output to one stack or less before removing the upgrade.
- Craft it with four Polonium Pellets in the corners, Ultimate Control Circuits above and below a Speed Upgrade, and netherite ingots on the left and right.
- For bulk smelting, put a Pattern Provider above an Ultimate Smelting Factory, set the top to item input/output and enable auto-eject. Use 16 Speed and 16 Energy upgrades plus one Stack Upgrade. A 64 sand → 64 glass processing pattern reduces the number of AE2 operations for large orders. Use a single-item pattern for exact quantities.

## Factory and storage changes in 1.4.26

- Search JEI for **Compacting Drawer Upgrade** (three tiers) or **Simple Compacting Drawer Upgrade** (two tiers). Use the normal compacting drawer recipe with redstone dust in place of the drawer. Right-click an existing Functional Storage item drawer using the upgrade. The drawer selects the stored form automatically. For the two-tier version, starting with an ingot normally pairs it with its block. Use the three-tier version for nuggets, ingots and blocks together.
- A conversion needs a compatible recipe chain, sufficient capacity and at most three storage upgrades. Separate unrelated items or add capacity before trying again. A refusal costs no upgrade.
- Adjacent vanilla clear glass blocks connect visually. Panes and stained glass are unchanged.
- Doubled vanilla gold generation attempts in all eight Tiered Mining Dimensions. Other dimensions retain their ore settings. Applies when chunks generate.

## Workshop additions in 1.4.25

- Added Cooking for Blockheads 21.1.26 and Polymorph 1.1.0 for choosing between matching recipes in supported crafting screens.
- Added the item tag `ce:irons_spell_scrolls` for Iron’s Spells ’n Spellbooks scrolls. In an Advanced Void Upgrade, choose Allow and Match Tags. Put a scroll in the tag slot, add that tag, and leave Match NBT off. Choose Void Always only if you want every matching incoming scroll destroyed. Test with a spare scroll before connecting an automated system.
- Expanded Apotheosis Salvaging Table recipes with material-specific returns. Existing salvage and affix recipes remain. Empty personal items and remove valuable attachments before salvaging equipment.
- Natural Iron’s necromancer spawns are restricted to night in dimensions with a normal sky cycle. Existing mobs, spawners and summons remain.
- Craft six ordinary sand into three Snad in any arrangement. Two sand can still make suspicious sand. Red Snad and Soul Snad recipes are unchanged.

## XyCraft Extractor

C&E exposes just the XyCraft Extractor. Core, Machines and World are required dependencies on both sides. Leave all three enabled. The C&E addon suppresses XyCraft terrain generation and other crafting recipes and hides the extra items. Override is no longer bundled. Existing chunks are preserved.

Craft one extractor with these rows, from top to bottom.

| Left | Center | Right |
| --- | --- | --- |
| Stone | Hopper | Stone |
| Iron ingot | Piston | Iron ingot |
| Iron ingot | Pointed dripstone | Iron ingot |

Use JEI for the applicable extraction recipes, including Applied Energistics 2. The pack retains Crafting Tweaks and fourteen collapsible groups for Sophisticated Storage and Sophisticated Backpacks. CC: Tweaked 1.122.0 includes the [private network access fix](https://github.com/cc-tweaked/CC-Tweaked/security/advisories/GHSA-g5h5-fp5g-fmx4). The small C&E Multiplayer JEI addon lets Compact Machines use the synchronized registry when playing on a dedicated server.

### Linux and Omarchy

For a new instance import **CE-Prism-Linux-1.4.24.zip** from [Releases](https://github.com/evander-davis/ce-minecraft-pack/releases/tag/v1.4.24). Choose Java 21. On Linux the launcher calls Packwiz directly. Keep your existing instance if you have one.

For an existing C&E instance without working updates, quit Minecraft and Prism. Download the [Linux setup utility](https://evander-davis.github.io/ce-minecraft-pack/prism/enable-linux-updates.py) and run it once with Python 3. You can also supply the instance directory as the last argument. Use the optional --check flag to inspect without making changes.

```bash
python3 enable-linux-updates.py
```

Verify the instance path and type APPLY. The utility backs up the launcher settings, supplies the verified bootstrap, enables the command below and updates the original 21.1.244 loader to 21.1.268. It sets aside superseded CC, owo and XyCraft Override builds after verifying their hashes. Check any existing custom launch command before replacing it. The utility leaves saves, maps, controls and shaders alone. Relaunch through Prism to receive published updates. Allow Packwiz to finish before joining. Do not choose to continue without updating if it reports a download failure.

If the correct loader and bootstrap are already installed, you can enable the instance override under **Edit → Settings → Custom commands** and paste this single line in the pre-launch field.

```text
"$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://evander-davis.github.io/ce-minecraft-pack/pack.toml
```

## Pack distribution

The raw Packwiz pack files are committed to the repository root on `main` and published by GitHub Pages at:

```text
https://evander-davis.github.io/ce-minecraft-pack/
```

`pack.toml` is the production entry point. It references `index.toml`, which in turn references the configuration, custom JARs, and mod metadata files served from the same Pages location. Prism runs Packwiz against `https://evander-davis.github.io/ce-minecraft-pack/pack.toml` before each launch.

Do not upload third-party mod JARs to this repository when Packwiz can resolve them from CurseForge. Add a CurseForge-hosted mod with metadata instead:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Invoke-Packwiz.ps1 cf add <project-slug-or-url>
```

This creates a small `mods/<project>.pw.toml` file containing the CurseForge project ID, file ID, filename, and hash. Commit that metadata file and the refreshed `index.toml`; Packwiz Installer will download the JAR directly from CurseForge and can resolve future updates with `Invoke-Packwiz.ps1 update <project>`. If CurseForge blocks third-party downloads, follow the official-alternate-host or hash-verified local-copy process under [Custom mods](#custom-mods).

## Local tooling

The workspace-local packwiz executable is located at:

```text
C:\Documents\minecraft\.toolchains\packwiz\packwiz.exe
```

Use the wrapper from this directory so packwiz's cache and configuration also stay inside the workspace:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Invoke-Packwiz.ps1 list
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Invoke-Packwiz.ps1 refresh
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Invoke-Packwiz.ps1 update <mod-name>
```

Review and test updates individually. Avoid publishing an untested `update --all` result.

Run the pack validation before publishing:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Test-Pack.ps1
```

Build the one-time Prism import ZIP with:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Build-Prism-Starter.ps1
```

Add `-Target Linux` to build the Linux ZIP. Both starter ZIPs are written under `dist/`. On its first launch, the Windows pre-launch script looks for the existing CurseForge `C&E 1.21.1` profile and copies player-owned data into Prism. It copies rather than moves, and never deletes the CurseForge copy.

## Player-owned files

The updater must never manage the following player state:

- `options.txt` (including keybinds)
- `xaero/` (waypoints and map history)
- `shaderpacks/`
- `config/iris.properties` (selected shader)
- `saves/`, `screenshots/`, and `schematics/`
- `servers.dat`
- world-specific JEI and Inventory Profiles Next state
- personal Collapsible Groups settings, expansion state and custom groups. C&E reserves the `ce_` prefix for shared group definitions.

`.packwizignore` prevents these paths from entering `index.toml`. `Test-Pack.ps1` independently checks the resulting index.

## Custom mods

JARs without a matching `.pw.toml` file under `mods/` are served directly from this pack. Keep only the active version of each custom mod here. Superseded builds belong in release archives, not beside the active pack.

The editable sources for the custom Fortune/refinement and biome-precipitation JARs are kept on the maintainer workstation at `C:\Documents\minecraft\CreateEnchantableMachineryFortune` and `C:\Documents\minecraft\ce-rain-everywhere`. Build those projects with Java 21, then copy only their release JARs into this repository's `mods/` directory.

Some third-party CurseForge projects disable downloads through other launchers. Where the author also publishes on Modrinth, this pack uses that official source. For restricted projects with no official alternate host, the Prism pre-launch script copies the exact hash-verified JAR from the player's existing CurseForge `C&E 1.21.1` profile. If that profile is absent, packwiz may require a one-time manual download from CurseForge; do not rehost those JARs in this public repository.

EventsLib uses STS15's official Modrinth release 1.0.56 because its CurseForge
download is excluded from the API. This satisfies Fargo's Talismans 2.3.1's
minimum EventsLib version of 1.0.55 and supports automatic fresh installations.

## Publishing

1. Push this directory to `https://github.com/evander-davis/ce-minecraft-pack`.
2. Enable GitHub Pages from the `main` branch and repository root.
3. Confirm that `https://evander-davis.github.io/ce-minecraft-pack/pack.toml` loads in a browser.
4. Run `Test-Pack.ps1`, commit the refreshed `index.toml`, and push only tested releases.
5. Configure the Prism instance pre-launch command after the final URL is known:

```text
"$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://evander-davis.github.io/ce-minecraft-pack/pack.toml
```

The initial Prism instance is distributed as a GitHub Release asset. After that one-time import, its pre-launch script migrates personal data once and packwiz updates the same instance before every launch.

## Crystal Flower enchanting integration (1.4.11)

Occultism and Gateways to Eternity are referenced through their CurseForge uploads, together with the required Modonomicon and SmartBrainLib releases.

`ce-crystal-enchanting-1.0.0.jar` is a standalone C&E addon. A Bumblezone Crystalline Flower whose base occupies a valid, unobstructed bookshelf position contributes +5 Eterna, +10 Quanta, and +2 enchanting hints. Normal Apothic stat and player caps apply. Grown flowers count once per plant; keep the flower's normal support block beneath it (for example, amethyst).

The enchanting screen gains a **Reroll (5 XP)** button. Each reroll costs five experience points, preserves the item and lapis, and updates the player's persistent enchanting seed. Creative mode is free. The server validates the open table, flower placement, item, and XP before rerolling.

The editable addon source on this Linux workstation is `/home/evand/Work/ce-crystal-enchanting`, beside this pack repository. Build with Java 21 using `./gradlew build` and run `./gradlew runGameTestServer` before copying its release JAR into `mods/`. Never ship the development `-smoketest.jar`.

On Linux, the repository wrapper selects `../.toolchains/packwiz/packwiz`. With PowerShell installed, run `pwsh -NoProfile -File ./Invoke-Packwiz.ps1 refresh` and `pwsh -NoProfile -File ./Test-Pack.ps1` for the same validation used on Windows.

## Exploration and accessory loot (1.4.12)

Added Mob Grinding Utils, Fargo's Talismans, Relics, Artifacts, and Reliquified Artifacts as CurseForge references, with Caelus, EventsLib, and OctoLib dependencies. Artifacts is pinned to **13.2.3**, which Reliquified Artifacts 1.0.8 requires exactly.

The existing `ce-loot-integration` addon is updated to **1.2.0**. It preserves the existing magic-loot integrations and adds tier-aware accessory coverage for 550 structure chest tables, including 249 with nonstandard paths. Relics and Reliquified Artifacts share one roll with the author's biome/dimension selection; unusual chest paths use curated location-themed pools. At default settings, the added accessory chances are 3% in common/storage chests, 8% in guarded rooms, 12% in treasure, and 16% in endgame rewards. Native vanilla loot remains unchanged.

Fargo's existing integrations are excluded from the extra rolls. New base chances are 3%, 5%, 6%, and 8% respectively; legendary bases appear only in the endgame pool at 0.8% overall. Finished talismans are not injected. Decorative containers, junk, progression dispensers, spawners, entity loot, and nested helper tables are excluded.

Editable source: `/home/evand/Projects/minecraft/ce_pack_tools/`. Build through `Build-LootAddon.ps1` from a hash-verified canonical inventory and run its regression validation. The generated `META-INF/ce-accessory-loot-audit.json` inside the addon records exact targets, probabilities, themes, and exclusions. Prism/Minecraft validation launches use workspace 2.

## Farming, ore charts and JEI groups (1.4.18)

Mystical Agriculture and its addons now register their full crop sets. Seed availability follows the installed materials and mods. Craft the seed bases and use the Infusion Altar for resource seeds. Boss materials and the Mystical Automation Crafter are enabled. Farming for Blockheads already supplies red fertilizer. PneumaticCraft adds compressed iron and crop supports. Crouching checks all nearby positions for plants, with the default 40% chance of a growth attempt per plant.

C&E Farm Compatibility adds Biomes We've Gone cutting, milling, extraction, food and market recipes, adjusts the Cozy Home Stump Chair and connects Reliquary XP to Create Enchantment Industry. Its Java 21 source is in the maintainer's `ce-farm-compat` project alongside `ce-mystical-rebalance`.

Just Enough Resources displays ore frequency by Y level in JEI. The 47 added modded ore charts use samples from 1,024 chunks each in the Overworld and Nether. Results vary with terrain. Left-click a group in JEI to expand or collapse it. Collapsible Groups 1.4.4 works with the JEI version required by Petrolpark. Growth Accelerator Tiers 1.0.4 works with NeoForge 21.1.244.

## Mining, building and farming (1.4.19)

In JEI, look up a specific ore block and open **World Gen**. Each mining tier has a separate page for the resources found in its sample. Check stone and deepslate ore blocks separately. The charts use 512 generated chunks per tier, sampled over two regions. Local peaks can differ, especially for rare ores or large deposits.

Sparse Structures now uses 1.2 for general spacing in new chunks. Mansions keep their separate factor of 2. Compact Machines loads all eight basic templates and their recipes on world load. The optional room upgrades remain separate.

Sheep can graze on lush grass and lush dirt even when mob griefing is off. Hoe the soil for Farming for Blockheads fertilizers. Golden and Rotten Eggs accept lush dirt, lush grass and lush farmland. Common crafting recipes accept lush variants. For machines that require vanilla dirt or grass, convert the lush block in the crafting grid.

The Iron, Glass, Ominous and Undead Chairs from Cozy Home and the Wood Chair from Twilight Forest Dungeons & Villages now have crafting recipes. Utilitarian and Supplementaries join Building Gadgets 2. Supplementaries is pinned to 3.8.9 for NeoForge 21.1.244.

C&E Prickle Compatibility 1.0.0 is now included for Prickle 21.1.11. It prevents intermittent Runelic currency configuration errors during world loading. Recheck its version range when updating Prickle.

## ME network and Draconic Evolution (1.4.20)

Applied Create adds mechanical crafting providers and rotational P2P tunnels. AE2 Pattern Crafter, AE2 Import Export Card, AE2 Network Analyser, AE2 Utility and AE2 Things expand pattern management, wireless inventory access, diagnostics and storage. AE2 Things 1.4.2-beta is the original project's NeoForge 1.21.1 build.

Logistics Network adds wireless logistics. Draconic Evolution uses Brandon's Core and the existing CodeChicken Lib. Search JEI for **ME Draconic Pattern Provider** to connect fusion crafting to AE2. Apothic Automation adds item transfer support to Apotheosis workstations, including upgrade supplies in Gem Cases.

## AE2 storage, wireless access and automation (1.4.21)

AEInfinityBooster adds wireless range and dimension cards. Keep the remote network loaded for cross-dimensional access. EnderDrives shares storage between ME networks by frequency. ME Requester maintains target stock levels, AE2 Crafting Tree displays crafting dependencies, and PackagedAuto handles large recipes.

Immersive Energistics adds ME wire connections. Soulplied Energistics connects Industrial Foregoing Souls to AE2. Advanced Peripherals provides the CC: Tweaked ME Bridge. Just Dyna Things expands Just Dire Things. These nine builds match the NeoForge versions installed in FTB Skies 2. The existing AE2 channel multiplier remains at 4×.

## Save compatibility and recipe fixes (1.4.22)

Utilitarian now keeps recipe advancements enabled to preserve existing unlocks. Advanced Peripherals no longer adds a manual to an existing inventory on first join. Both changes use shared mod defaults.

C&E Pack Compatibility 1.0.0 handles incomplete PackagedAuto packages in JEI, avoids duplicate Create potion registration and queues Create Big Cannons client setup on the main thread. It repairs the shared enchantment and wrench tags, marks absent integrations optional, and restores six Twilight Forest Dungeons & Villages recipes, Create Deco placard dyeing and Create BB match crafting. It also provides blackstone polishing fallbacks, fixes asset references and restores chain sounds using vanilla audio.

The addon uses built-in mod resources and has no save migration. Its Java 21 source lives alongside the other maintainer projects in `~/projects/minecraft/ce-pack-compat`.
