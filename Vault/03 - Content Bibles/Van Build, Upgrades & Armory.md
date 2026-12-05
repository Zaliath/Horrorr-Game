---
type: content
status: live
place: main
tags:
  - type/content
  - status/live
  - place/main
  - system/van
  - system/combat
updated: 2026-12-03
---

# Van Build, Upgrades, ChuteShop & Armory

Back to [[00 - Dashboard]] · Related: [[Van & Physics Gotchas]] · [[Economy, Tax & Progression]] · [[Monsters Index]]

---

## 1. R.E.P.O.-Style PDA Physics Tether (`TetherGrabService` / `TetherGrabController`)
- **Click-and-Hold `[LMB]`** fires a curved orange `Beam` from `ParallaxWristPDA.Screen.PDATetherEmitter` to `GrabAttachment`, levitating items with `AlignPosition` + `AlignOrientation` (scroll distance `3.2–11.0` studs, `[R]` rotate).
- Works on `ChuteShop` shelf/pad items, `DeliveryBox` parcels, `OwnedVanModules`, mounted `DeliveryVan.PlacedVanModules` (`0.35s` hold-to-detach), `MonsterParts`, and `MonsterCorpses`.

---

## 2. Modular 3D Grid Van Build System (`VanBuildDefs` / `VanBuildService` / `VanBuildController`)
Zero 2D build GUI — holding an `OwnedVanModule` near `DeliveryVan` illuminates 3D `SurfaceGui` grids across **12 rigid chassis-welded surfaces**. Releasing `[LMB]` over a valid green `W × H` footprint mounts & welds it cleanly.
- **Budgets:** `MaxPower = 10` base (`+2`/Engine tier, `+4`/Generator tier) · `MaxMounts = 8` base (`+2`/Armor tier, `+1`/Generator tier).
- **Free Starters:** `Screen_T1_Basic` (`CabDash`), `CamMonitor_T1` (`CabHeader`), and 2 `Camera`s (`RearHeader` & `CargoBulkhead`).

### All 15 `ReplicatedStorage.Assets.VanModules`
| Module | Size | Price | Power / Mount | Function |
| --- | --- | --- | --- | --- |
| `Camera` | `1×1` | Stock | `1 PWR` | Dynamic CCTV feed (Rear/Cargo angles counter [[StareMonster]]). |
| `Screen_T1_Basic` | `2×2` | Free / `$60` | `1 PWR` | `SA-40 // BUDGET SURPLUS` CRT Route Tracker. |
| `Screen_T2_Courier` | `2×2` | `$150` | `2 PWR` | `SA-80 // ROUTE TRACKER` with dials & sun-hood. |
| `Screen_T3_TacticalDual` | `3×2` | `$260` | `3 PWR` | `SA-120 // TACTICAL TRACKER` w/ 5-LED signal bar & encoders. |
| `Screen_T4_CommandArray` | `3×2` | `$400` | `4 PWR` | `SA-200 // PARALLAX TRACKER` w/ safety bumpers, map-light & `ThreatAlertBanner`. |
| `CamMonitor_T1` | `2×2` | Free / `$80` | `1 PWR` | `CV-10` single-feed CCTV monitor (click to cycle). |
| `CamMonitor_T2` | `3×2` | `$195` | `2 PWR` | `CV-50` 5-Ch + `ALL CAMS` multi-grid CCTV monitor. |
| `Minigun` | `2×2` | `$380` | `3 PWR / 2 MNT` | Manned rotary turret (`[E]` mount, `[LMB]` fire, `[R]` `$45` reload / 150 rds). |
| `Blade` | `3×1` | `$145` | `1 MNT` | Cleaves latching/rammed monsters *(inflicts `-5%` to `-9%` van recoil wear)*. |
| `Spike` | `2×1` | `$110` | `1 MNT` | Impales latching/rammed monsters *(with recoil wear)*. |
| `SpikedBumper` | `6×2` | `$260` | `2 MNT` | Heavy front ramming array *(with recoil wear)*. |
| `Ladder` | `2×4` | `$75` | `1 MNT` | Climbable `VanClimb` truss to `RoofExterior`. |
| `Chair` | `2×2` | `$90` | `1 MNT` | Bolted crew/gunner seat (`CanTouch = false`, `[E]` sit). |
| `GunRack_Compact` | `2×2` | `$120` | — | 2-slot wall weapon rack with 3D mounted gun visuals. |
| `GunRack_Heavy` | `3×3` | `$210` | `1 PWR / 1 MNT` | 4-slot heavy weapon rack. |

---

## 3. 10 Tiered Van Upgrades (`UpgradeService` / `VanUpgrades`, 3 Levels Each)
Visible massless 3D parts under `DeliveryVan.UpgradeAttachments` (bought via `PixelGame_VanUpgrades` or `ChuteShop`):
1. **`Engine`** — `+6` studs/s top speed/lv.
2. **`Lights`** — Halogen Fog Bar (`+25` studs throw/lv).
3. **`Armor`** — Bullbar & Grates (`-15%` ram/collision damage/lv).
4. **`Cargo`** — `+4` parcel capacity/lv.
5. **`FuelTank`** — `-20% / -38% / -55%` fuel burn + full tank top-up.
6. **`Generator`** — `+4` Max Power, `+1` Max Mount, `+20%` `[Q]` boost regen/lv.
7. **`MedStation`** — Cab Trauma Medbay (`+2 / +4 / +6.5` HP/s & stamina regen inside van).
8. **`ReinforcedGlass`** — `-25% / -50% / -75%` glass damage, `+2.5/5/8s` [[WindowMonster]] hold, slower [[GremlinMonster]] crawl.
9. **`SonicHorn`** — `+35% / +70% / +100%` `[H]` flinch, multi-charge [[Colossal Chaser]] stun & Window/Door stagger.
10. **`ShockCoil`** — Auto-zap latched Window/Door/Cargo/Gremlin monsters (`45s / 28s / 16s` CD).

- **Repair Bay (`VanDamageService`):** Tracks 6 zones (`Front`, `Body`, `Headlights`, `Windshield`, `WindowL`, `WindowR`), supports `FIX -1`, per-section `ALL`, and `REPAIR ALL -10%`.

---

## 4. Depot Armory & 8 Blender PBR Weapons (`CombatService` / `WeaponDefs`)
2-slot loadout (`PixelGame_Hotbar` sleek 3-slot bar: `[1]` Flashlight, `[2]` Weapon 1, `[3]` unified **Misc Slot** merging Weapon 2 + Jerrycan + Pepper Spray + carried items + BioPouch, with `[4]`/RMB to cycle Misc when unarmed with a bag and `[Q]` Quick-Swap; owning a Survival Bag unlocks **`Slot_4` (`[4]` / click)** to toggle the expandable **Bag Tray** above the hotbar with **`[J]` / `[K]` / `[L]`** bag slot selection). **Fear trade-off:** Drawing any weapon stows your Flashlight (`FlashlightOn = false`); loud shots shrink `MonsterService` cooldowns and attract [[CreepyCrawlies]], [[ForestHunter]], [[Karnabo]], and [[Colossal Chaser]].

| Weapon | Buy | Ammo Refill | Damage & Weakpoint | Reload | Noise | Best Against |
| --- | --- | --- | --- | --- | --- | --- |
| **Flintlock** | `$85` | `$25 / 6` | `135` (`2.4×` weakpt) | `2.75s` | `220` | Chaser eye-flinch, big single burst |
| **Glock** | `$160` | `$35 / 15` | `28` semi-auto | Fast | `95` | Quiet sidearm |
| **Shotgun** | `$285` | `$45 / 8` | `24 × 8` pellets | Shell-by-shell | `175` | [[CreepyCrawlies]], [[PorchLurker]], [[CargoMonster]] |
| **Rifle** | `$340` | `$55 / 24` | `34` select-fire | Mid | `145` | Mid-range sustain |
| **Sniper** | `$440` | `$60 / 5` | `180` (`2.6×` weakpt, 4.5× scope) | `3.1s` | `230` | [[Colossal Chaser]] eye flinch (`1.45s`), [[ForestHunter]] eyes, [[Karnabo]] headshots |
| **Crowbar** | `$45` | Free | `65` melee | None | `0` | Silent; breaks Crawlie grabs, 2-hits [[CargoMonster]] |
| **Road Flare** | `$40` | `$25 / 2` | `28s` crimson light | Throw | `0` | Scatters Crawlies/[[Fogwardens]], repels [[PorchLurker]], blinds [[ProgenitorCrawlie]] |
| **Bear Trap** | `$65` | `$45 / 1` | Ground snare (reusable) | Deploy | `0` | Crushes Crawlies; snares [[ForestHunter]] `4.6s` |

---

## 5. `ChuteShop` (`BUY GEAR` / `SELL BODIES`) & Tiered Flashlights
- **23 physical shelf items** across 4 lit bays (`WeaponsRackBay`, `ItemsGearRackBay`, `VanUpgradesRackBay`, `VanHeavyPartsBay`), restocking in `1.5s`.
- **Mode Switch (`[R]`):** Toggles Warm Amber (`BUY`) ↔ Phosphor Green (`SELL` for `BioSalvageService` corpses & Specimen Pouch parts) with hydraulic `DropShroud` checkout (`[E]` or pull lever).
- **4 Flashlight Tiers (`FlashlightDefs` / `FlashlightService` / `FlashlightController` / `ReplicatedStorage.Assets.Tools.FlashlightModels`):**
  - `Level 0` — `Starter Rusty Flashlight` (`LV0 RUSTY LIGHT`, spawn): `45s` battery health (dies fast), always flickering (`0.85` baseline flicker, `0.26` floor), `32`-stud range (`5.2` hotspot / `1.15` spill / `0.55` bounce) *(readable in pitch-black night, weak rim-flank vs [[ProgenitorCrawlie]])*.
  - `Level 1` — `Item_TacticalFlashlightPro` (`LV1 TAC LIGHT`, `$95`, Shift 1): `110s` battery, occasional flicker (`0.30`), `54`-stud reach (`46` hotspot + `40` far relay at `-14`), `9.2` hotspot / `2.10` spill / `3.20` far brightness *(sears/strips armor on Progenitor)*.
  - `Level 2` — `Item_HeavyFloodTorch` (`LV2 FLASHLIGHT`, `$165`, Shift 2): `210s` battery, zero baseline flicker (`0.0`), `80`-stud reach (`60` hotspot + `56` far relay at `-24`), `14.0` hotspot / `3.20` spill / `5.80` far brightness.
  - `Level 3` — `Item_UVAnomalyLight` (`LV3 SUPER LIGHT`, `$210`, Shift 3): `360s` battery, zero baseline flicker (`0.0`), `96`-stud reach (`60` hotspot + `60` far relay at `-36`), `20.0` hotspot / `4.60` spill / `9.20` far brightness *(blinds & loosens [[ProgenitorCrawlie]] grip; strongly resists monster flicker)*.
  - *Models, Shoulder Harness & AA Batteries:* Everyone spawns at `Level 0` (no gamepass tier skip); `FlashlightService` dynamically swaps `Flashlight_Lv0..3` models from `ReplicatedStorage.Assets.Tools.FlashlightModels`. `[T]` Shoulder Clip is **locked until buying `Item_BatteryCrate` (`$50`)** in `ChuteShop` (`UnlockedShoulderClip`), which unlocks the flush-fitted R6 `ShoulderFlashlightHarness` without auto-clipping or auto-turning ON the flashlight (`FlashlightOn` stays as-is so battery is never wasted). **Zero passive/Depot/Van auto-recharge:** flashlights never recharge by themselves—players scavenge physical **AA Batteries (`+45%` charge each)** spawned across the map by `ChunkBuilder` (house porches, roadside/pull-off car wrecks, burning wrecks, police roadblocks/blockades) and inside **Emergency Salvage Chests (`SalvageService` Bay 03)**, carrying up to `3 / 5 / 7 / 9` spares (scaled by `BackpackTier`) and loading them via `[R]` (unarmed on foot) or `HotbarController` Slot 3 / Bag Tray `[J/K/L]`.
- **3 Survival Bag Tiers (`ChuteShop` — `BackpackTier` `0 → 3`, `ChuteShopService:attachWorldBackpack` + `BagAnimController`):**
  - Every purchased bag visibly mounts onto the character (`EquippedFieldBackpack`) with flush-fitted R6 straps/belts and a dynamic `BackpackJoint` (`Motor6D` bounce & grab jiggle, auto-hidden in 1st person `< 1.8` studs), plus a **replicated 3-phase Reach-and-Pull / Reverse Stow Animation (`BagAnimController`)** where the player's hands reach to the exact bag location, rustle/jiggle the pack, and physically pull out or tuck away items (`Flashlight`, `Weapons`, `AA Battery`, `Jerrycan`, `Pepper Spray`, `Specimens`).
  - **Hotbar ↔ Bag Storage (`BagSlot1..3`):** Players can **drag-and-drop** items between Hotbar Slots `1–3` and Bag Slots `[J]`/`[K]`/`[L]` (or drag out to move back to Hotbar, or swap bag slots), **OR** equip an item (weapon or flashlight) and press **`[J]`/`[K]`/`[L]`** on an empty bag slot (`STOW ITEM`) to stow it directly into that slot. Pressing `[J]`/`[K]`/`[L]` on an occupied slot pulls & equips/uses it (or stows it back if already held). Opening the Bag Tray (`[4]`) rests the off-hand on the bag strap.
  - `Tier 0` (No Bag): `1–2` Specimens (`2` unarmed / `1` w/ primary weapon), `2` Weapons, `1` Jerrycan, `3` Pepper Spray (`0` wt).
  - `Tier 1` — `Item_CinchBundle` (`$55`, Shift 1): **Left Hip** cinch sack with flush leather waist belt & brass hip carabiner (`4` Specimens, `2` Weapons, `2` Jerrycans, `4` Pepper Spray, `+2` wt).
  - `Tier 2` — `Item_CourierPouch` (`$115`, Shift 2): **Left Waist** satchel with waist belt & diagonal cross-body courier strap (`6` Specimens, `3` Weapons / `Slot 3`, `2` Jerrycans, `5` Pepper Spray, `+4` wt).
  - `Tier 3` — `Item_FieldBackpack` (`$195`, Shift 3): **Back** expedition rucksack with dual shoulder straps, sternum buckle & hip belt (`8` Specimens, `3` Weapons / `Slot 3`, `3` Jerrycans, `6` Pepper Spray, `+6` wt).
- **Other Shelf Gear:** Medkits (`+55 HP`), Pepper Spray (`[X]` cone stun/repel), Adrenaline Stamina Kits, Hands-Free Shoulder Clips (`[T]`), and **Gas Canister & Lighter Kit (`Item_OilFireKit`, `$75`)** (`OilFireService` / `OilFireController` — pours spatial-hashed surface-aligned glossy oil trails `[LMB]` and ignites cascading fire walls with the brass Lighter or Road Flares to burn & repel monsters).
