---
type: content
status: live
place: main
tags:
  - type/content
  - status/live
  - place/main
  - system/map
  - system/contracts
  - system/forest
updated: 2026-12-05
---

# Contracts, Procedural Map, Traffic & Weather

Back to [[00 - Dashboard]] · Related: [[Streaming, Collision & Creative Rules]] · [[Visual Style, Palette & Scale]] · [[Monsters Index]]

---

## 1. Ceiling Drop-Cage Polaroid Contracts (`ContractService` / `ContractDefs`)
Drops `MaxPicks + 2` wrought-iron cages from the warehouse archway (`X = -39, Y = 38.8 → 6.35, Z = 272.4`): **Shift 1** (`1` pick / `3` cages), **Shift 2** (`2/4`), **Shift 3+** (`3/5`).
- **Selected:** Polaroid burns top→bottom (green fire), cage cracks bottom→top, Polaroid pins onto `DeliveryVan.ContractCorkboard`.
- **Unselected:** Polaroid burns bottom→top (orange embers), `CageConnector` snaps, cage falls and rusts top→bottom within `5s`.

| Contract | Payout / Salvage Bonus | Gameplay Modifier |
| --- | --- | --- |
| **`Karnabo`** | `$165` kill bounty + BioSalvage | Spawns neutral roadside [[Karnabo]] (`Monster16_Karnabo`); provokes on stare/light/ram/gunshot. |
| **`IntoTheFog`** | `+45%` payout, `+25%` salvage | Dense highway fog; [[Mothman]] & [[CreepyCrawlies]] emerge from mist. |
| **`MothmanOmen`** | `+40%` payout | Perched `Monster15_Mothman` causes camera distortion & whispers until spotted. |
| **`CrawlieSwarm`** | `+35%` payout, `+50%` salvage | `2×` [[CreepyCrawlies]] swarm spawns. |
| **`BlackoutHighway`** | `+40%` payout | Darkened highway environment. |
| **`ColossalGrounds`** | `+65%` payout | Heightened [[Colossal Chaser]] threat pressure. |
| **`Contract_MidnightBrood`** *(referenced in `ProgenitorMonster`)* | High risk | Allows [[ProgenitorCrawlie]] to spawn outside `BackFogBarrier` (under-van shadows, house light snuffing, dark treeline). |

---

## 1b. Per-Player Run Card Upgrades, 4 Difficulties & Fear Escalation
- **Per-Player Run Card Draft (`CardUpgradeDefs`, `CardUpgradeService`, `CardUpgradeController`):** Shift 2+ Depot arrivals (and Cmdr `dropcards`) lower 3 wrought-iron drop-cages (`X = -18.0, -13.2, -8.4, Z = 272.4`) opening `StarterGui.PixelGame_CardDraft`. Every player drafts from an independent 3-card offer (upgrades `LV 1–3` or new cards), **Run-only (`[RUN ONLY]`, no permanent cards)**, across 5 rarities (`Common`, `Uncommon`, `Rare`, `Epic`, `Curse`), `2` rerolls, 6 tag synergies (`FIRE`, `ARMOR`, `SPEED`, `OPTICS`, `SALVAGE`, `CURSE`), and strict `StatCaps`. Active cards pin to the massless welded `DeliveryVan.UpgradeCardRack`.
- **4 Difficulties (`DifficultyDefs`):** `CASUAL`, `STANDARD`, `HARDCORE`, and `NIGHTMARE` selectable in Lobby bays and Shift 1 Prep (Wrist PDA / Cmdr `setdifficulty`).
- **Fear Meter Escalation (`BioSalvageService` -> `MonsterService`):** Loud gunshots (`CombatService`, `VanBuildService` Minigun) and rotting corpses drive `Fear` (`0..100`) and `workspace:SetAttribute("CrewFearTier", 0..3)`, accelerating `directorCooldown` and pulling bigger/apex monsters (`Karnabo`, `Wulver`, `PhantomSemi`, `ChaseMonster`, `SpireStalker` on Shift 3+, `Progenitor`) at `70%+` and `90%+`.

---

## 2. Procedural Map Network (`MapService`, `ProceduralRoadGraph`, `ChunkBuilder`)
- **Streaming & Forest Density (`v794`–`v804`):** `SPAWN_RADIUS = 920`, `DESPAWN_RADIUS = 1080`, `MAX_SPAWNS_PER_TICK = 8` (`0.25s` interval, Ring-1-first sorting), `FOREST_BORDER_RADIUS = 3` (`300` studs past the road — well past `FogEnd = 210` with outer `ForestBoundary` & corner-wrapped `BuildPineRidgeSegment` dark treeline backdrop sealing all 90° convex corners via concave-safe `padLeft`/`padRight`, `v799`). Goldilocks Ring 1–3 tree density (`v804`): **Ring 1** `6–7` trees (`43%` full-fidelity `Ultra` custom Blender trees including `Tree_HorrorPine_Sagging`, shadows ON), **Ring 2** `5–7` trees (`22%` lighter `29–44`-part `customLightTreeNames`, `CastShadow = false`), **Ring 3** `4–6` lightweight 1-part deadwood fog silhouettes (`CastShadow = false`). Endless forward Factory Depot relocates `6–8` cells ahead each shift.
- **11 Road Templates** (`Road_CulDeSac` excluded → zero dead ends): `Road_Straight`, `Road_Cracked`, `Road_Turn90`, `Road_TIntersection`, `Road_Bridge` *(flush `BridgeApproachBankNorth/South` + deepened `RiverBank` wedges sealing all approach gaps, `v795`)*, `Road_PulloffBay`, `Road_DamagedRough`, `Road_CrossIntersection`, `Road_Roundabout`, `Road_SCurve`, `Road_WideTurn90`.
- **6 Looping Macro Formations (no back-to-back repeats):**
  1. Deep-Forest Wing ("Out-and-Back Sweep", 4–5 cells out)
  2. Staggered Asymmetrical "Z-Split"
  3. Ghost-Town "Crossroads Village Block" (5×5 roundabouts/crosses + 4–6 decor houses)
  4. Long Forest Backroad with Mid-Way Bailouts (9 cells, 300 studs out)
  5. Double-Roundabout "Figure-8 / S-Hub" (separated by `Road_Bridge`)
  6. Sweeping S-Curve Chicane Split
- **3 Rare Highway Landmarks (`Atomic`):** `Landmark_CoveredBridge`, `Landmark_PoliceRoadblock` (strobes), `Landmark_BurningWreck`.
- **Walk-Inside 2-Story Haunted Manors ([[Haunted Manors & Contraband]], `v783`–`v794`):** `2` Manors on Shifts `1–3` → `3` on Shifts `4–6` → `4` on Shifts `7–9` (`Manor_A_GrandFoyer` / "Blackwood Estate" & `Manor_B_HearthLodge` / "Ashvale Manor Lodge", 100% Blender 5.3 PBR, `Atomic`, `96` studs lateral with `78`-stud tree-free clearings, `>= 12` spine cells / `~2,000+` studs past Depot and `MIN_MANOR_GAP = 14` spine cells / `~2,200+` studs apart, gravel driveway, lit `ManorEstateSign`, and full-footprint `FootprintHalfX/Z` grass suppression in `ForestAtmosphereController`). `1–2` mandatory stops per shift are promoted to `INSIDE DROP` Haunted Manors (`InteriorDropTable.ManorDropPad`); [[PorchMonster]] skips manors.
- **5 Creepy Backwoods Clearings (Rings 1–2, 17-stud tree-free ring):** `Prop_AbandonedWell`, `Prop_OldGravestones`, `Prop_WoodsTotem`, `Prop_AbandonedCampfire`, `Prop_HuntingBlind_Rotted`.
- **Creeping `BackFogBarrier`:** `3,200`-stud wide trailing dark-fog & debris wall `10–11` cells behind `maxReachedSpine`. Swallowing an undelivered house auto-marks it **MISSED** (never softlocks). Houses [[Fogwardens]] & [[ProgenitorCrawlie]].
- **Ambient Traffic (`TrafficService` / `TrafficSedan`):** Max `2` sedans (`115` parts, `Persistent` streaming, paused during [[PhantomSemi]]). Right-hand lane (`+11.5`), passes obstructions, honks/waits, reverses (`3.4s`) or executes `1.15s` U-turns.

---

## 3. Live `ForestQuality` Presets (`ForestAtmosphereController`, `v738`)
Switched live via **Wrist PDA (`[M]`) → Settings** (default `"High"`). Distance-culled foliage spawns **far ahead in the dark fog** (zero headlight pop-in), recycles `> 72` studs behind while driving, and limits wind-sway CPU to `SwayRadius`.

| Preset | Grass / Fern / Briar Pool | Fog Spawn Band | Sway Radius | Features Active |
| --- | --- | --- | --- | --- |
| **`Low`** | `0 / 0 / 0` | `—` | `0` | Gravel/mud shoulders, guide posts, wet puddles, pine-ridge backdrop, mud patches, moonlit `Atmosphere`, volumetric light cones (max FPS). |
| **`Medium`** | `28 / 10 / 5` | `165–225` studs | `0` | + 4 custom horror trees with **Medium-only far-fog LOD** (culls `CanopySway_*` beyond `255–275` studs past `FogEnd = 210` + trims `CanopySway_Tip_*` pine micro-tips), close-only tree/prop shadows (`<= 135` studs, `0` berm shadows), far-fog story prop cull (`> 220` studs), and `12 Hz` throttled foliage recycling (`-63%` rendered forest parts & `-98.6%` shadow casters vs `High`). |
| **`High`** | `96 / 38 / 20` | `185–280` studs | `92` studs | + Full custom tree canopies & shadows, unified storm-reactive wind sway (3D grass/ferns + tree canopies within 148 studs), [[SpireStalker]] branch shudder & leaf bursts, ground mist ribbons (10), skittering leaves (18), forest dust motes. |
| **`Ultra`** | `156 / 60 / 30` | `205–325` studs | `104` studs | + Max foliage density, headlight/flashlight dust motes, storm puddle rain-ripple splashes (16). *(`UltraTreelineCount = 0` permanently — zero close tree pop-in!)* |

---

## 4. Rain & Living Forest Audio (`RainController`, `AudioController`)
- **Rain (`RainController`):** 8-curtain exterior rain + close on-foot rain-needle halo (strictly open-sky outdoors), 28 dynamic glossy floor puddles, 34 ground ripple rings, 38 outdoor refractive camera lens drops, and **202 + 72 true 3D refractive `Glass` window beads** on all 6 van glass panes (`CurrentCamera.RainSystem.VanWindowDrops3D`, single `BulkMoveTo`).
- **Living Forest Audio (`AudioController`):** `ForestBranchRustle`, `StormWindGusts`, and `ForestNightCrickets` — crickets **cut dead silent** whenever [[SpireStalker]] or [[Colossal Chaser]] is active nearby (and ambient rain ducks when [[ForestHunter]] stalks).
