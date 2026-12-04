---
type: content
status: live
place: main
tags:
  - type/content
  - status/live
  - place/main
  - system/contraband
  - system/map
  - system/economy
updated: 2026-12-03
---

# Walk-Inside Haunted Manors & Cursed Contraband

Back to [[00 - Dashboard]] · Related: [[Economy, Tax & Progression]] · [[Contracts, Map & Weather]] · [[Tags, Attributes & Remotes]] · [[Two-Place Architecture]]

> Shipped in **`v783`** and rebuilt 100% in Blender 5.3 PBR in **`v788`** (`"The game part"`, `placeId: 93445054108906`). Transforms Graveyard Express from pure roadside porch-drop driving into a high-stakes **drive → deliver → breach massive 2-story Blender PBR haunted estates → loot 8–12 supplies & 2–3 Cursed Contraband under ambient flicker & dark-house interior ambience → survive 35s Curse Surge & haul back to depot → sell on `ChuteShop` `SELL` pad to clear Quota / cancel Corporate Audit** loop.

---

## 1. Two 100% Blender 5.3 PBR Walk-Inside Haunted Manors (`ReplicatedStorage.Assets.HauntedManors`)
Both manors are modeled, UV-unwrapped, and textured **100% in Blender 5.3** (`Assets/HauntedManors/Manor_A_GrandFoyer.{blend,fbx,glb}`, `Manor_B_HearthLodge.{blend,fbx,glb}`, 12 bespoke `1024px` PBR sets under `Assets/HauntedManors/PBR/` including museum oil paintings & Persian rugs), imported with full `SurfaceAppearance` maps, and packaged with `ModelStreamingMode = Atomic`, `PrimaryPart = ManorRoot` (`Y = 1.00`, upright `UpY = 1.000`), crisp invisible `ManorColliders` (floor slabs, perimeter walls, balcony rails, `RoofCap`, smooth `WedgePart` stair ramps), articulated Blender oak double front doors (`FrontDoors.FrontDoorL/R` pivoting child meshes via `RelToDoor` + instant open-pose sync on stream-in), `InteriorDropTable.ManorDropPad`, flickering `ManorLights`, and `ManorMarkers` (`ContrabandSpot_1..6`, `SupplySpot_1..14`, `SwarmSpawn_1..3`).

| Template | Estate Name | Dimensions | Meshes / Lights | Interior & Exterior Highlights |
| --- | --- | --- | --- | --- |
| **`Manor_A_GrandFoyer`** | **Blackwood Estate** | `119 × 67 × 88` studs | `23` Blender MeshParts (`20` PBR SAs), `25` flickering lights | Gothic dark brick exterior, stone quoins, octagonal witch turret with slate spire, fluted-column stone portico, crooked shutters, roof dormers, 2-story crimson-damask vaulted atrium, gleaming mahogany floors, grand split oak staircase with crimson runner & brass rods, framed museum oil paintings (Storm Galleon, Breaching Whale, Cliff Manor), 2-tier 10-arm chandelier, drawing room (fainting sofas, velvet armchairs, grandfather clock, mirrors, palms), library (packed bookcases, candlelit oak table), dark-navy floral carpeted 2nd-floor gallery. |
| **`Manor_B_HearthLodge`** | **Ashvale Manor Lodge** | `115 × 65 × 90` studs | `22` Blender MeshParts (`19` PBR SAs), `22` flickering lights | Timber-Gothic hunting lodge with stone foundation, half-timber cladding, gabled timber portico, protruding triple bay windows, cross-gable roof & exterior rustic brick chimney stack, warm slatted cedar 2-story cathedral hall, roaring inward-facing brick fireplace, crimson fringed Persian lodge carpet, straight crimson-carpeted staircase with brass rods, candlelit dining parlour with articulated 5-blade spinning Blender ceiling fan (`ManorCeilingFanHub`), bookcases, rolltop desk & evergreens. |

### Procedural Placement, Ambient Horror Flicker & Dark-House Ambience (`ProceduralRoadGraph`, `ChunkBuilder`, `ContrabandController`, `AudioController`, `WildlifeAmbianceController`, `RainController`)
- **Manor Scaling & Wide Spacing (`v790`):** `2` Haunted Manors on Shifts `1–3` → `3` on Shifts `4–6` → `4` on Shifts `7–9` (`2 + math.floor((shift - 1) / 3)`). First manor spawns **`>= 12` spine cells (`~1,200–2,100+` studs)** past the Depot (`Stop #1` is always a roadside warm-up delivery), and consecutive Haunted Manors maintain **`>= 14` spine cells (`~1,400–2,300+` studs)** between estates (`ProceduralRoadGraph`).
- **Hybrid `INSIDE DROP` Stops:** `1–2` mandatory shift delivery stops per shift are promoted to walk-inside Haunted Manors (`InteriorDropTable.ManorDropPad`); extra manors on Shift `4+` spawn as optional roadside loot estates. [[PorchMonster]] skips Haunted Manors.
- **Lot Clearance & Signage:** Spawned `96` studs lateral off the road (`54`-stud river margin) with a `78`-stud tree-free clearing (`94`-stud hill clearing), `24×34` gravel `ManorDrivewayWalk`, lit Victorian `ManorEstateSign`, and full-footprint grass suppression (`FootprintHalfX`, `FootprintHalfZ`, `BBoxOffsetZ` in `ForestAtmosphereController`). All non-collidable `BlenderMeshes` have `CanQuery = false` so Creepy Crawlies raycast cleanly along real floors/stairs/walls with zero invisible walls.
- **Ambient Horror Light Flicker (`ContrabandController`):** All `ManorLights` (`Chandelier`, `Sconce`, `Candle`, `Fire`) run organic flame/filament flutter plus periodic vintage brownout sputters whenever not in Curse Surge.
- **Complete Indoor Ambience Isolation (`InManorZone` in `ContrabandController`, `AudioController`, `WildlifeAmbianceController`, `RainController`):** Stepping inside any manor bounding box (`InteriorHalfX/Z + 3.5`, `MaxY + 4`) sets `LocalPlayer:SetAttribute("InManorZone", true)`, cleanly muting **100% of outdoor eerie music, forest drone, wind, branch rustle, gusts, crickets, wildlife `CricketsNightLoop`/`LeavesRustleLoop`/one-shots, outdoor tension/panic beds, and outdoor rain loops**, leaving ONLY the subtly balanced 3-layer oppressive dark-house interior ambience (`ManorVoidDrone = 0.23`, `ManorSubPulse = 0.18`, `ManorGroanSwell = 0.24`, or custom `ManorInteriorAmbience` override at `0.34`; local source `Assets/audio/ManorInteriorAmbience.wav`).

---

## 2. Four Cursed Contraband Artifacts & Boosted Indoor Supplies (`ContrabandDefs` / `ContrabandService`)
Each spawned Haunted Manor places **`2–3` Contraband items** *(unchanged)* in `Workspace.ContrabandItems` *(survives highway chunk despawn when hauled in `DeliveryVan`!)* plus **`8–12` indoor supplies** (`SUPPLIES_PER_MANOR_MIN = 8`, `MAX = 12`, across `14` `SupplySpot`s — guaranteeing `3× AA Batteries`, `3× Stale Rad-Cola`, `1× Canned Rations`, and `1× Stashed Cash` plus random extras). Full Blender 5.3 sources, PBR sets & Cycles previews live in `Horrorr-Game/Assets/HauntedManors/`.

| Item ID | Name | Base Value | PEAK Weight | Active Carry / In-Van Curse & Counterplay |
| --- | --- | --- | --- | --- |
| **`Contraband_CursedClock`** | Cursed Mantle Clock | `$240` | `+10` | Periodically chimes loudly (`14–21s`) → builds nearby Fear (`+8`) and lures monsters (`ReportGunshotNoise`). Press **`[R]`** (carried or loose) to muffle for `38s`. |
| **`Contraband_HauntedRadio`** | Haunted Static Radio | `$285` | `+8` | Broadcasts spatial distorted AM radio static & warped ghost-frequency bursts (`18–26s`, zero TTS — TTS is strictly reserved for Pip's 2nd warning alarm!), flickers van headlights, drains `-2` van fuel, and builds Fear (`+6`). Press **`[R]`** to smack/mute for `42s`. |
| **`Contraband_BioVial`** | Unstable Bio-Vial | `$340` | `+9` | **Fragile:** throwing (`[LMB]`) or hard van crashes (`Δv >= 34`) crack it (`-25%` value per crack) or shatter it on hit 2 into a toxic Fear mist (`+30` Fear + green mist burst). Drop gently with **`[G]`** or carry via PDA Tether. |
| **`Contraband_HeavySafe`** | Heavy Corporate Safe | `$460` | `+28` | Massive PEAK carry weight AND reduces `DeliveryVan` acceleration & top speed (`ContrabandWeightPenalty` `+0.14` per safe in cargo). |

- **Controls & Compatibility:** `[E]` pick up (`CarryAnimController` + FP lowered offset), `[G]` drop, `[LMB]` toss, `[R]` muffle/mute; 100% compatible with **`TetherGrabService`/`TetherGrabController`** (`TetherContrabandWeight`), **`DeliveryVan` moving cargo ownership (`VanDrive`)**, and **`ChuteShopService` `SELL LOOT / BIO` pad**.

---

## 3. 35-Second Curse Surge, Scary Alarm Soundscape & Permanent Seal (`ContrabandService`, `ContrabandController`, `AudioController`, `CreepyCrawlieMonster`)
- Lifting the **first** Contraband inside any Haunted Manor triggers its **`35s` Curse Surge**:
  1. Warm sconces & chandeliers blow out with spark bursts + echoing estate doom gong into erratic crimson emergency flicker.
  2. **Scary Curse Surge Alarm Shift (`AudioController`, `v794`):** Calm manor ambience smoothly ducks `-86%` while a 4-layer horror alarm takes over (`ManorSurgeKlaxon` distorted echoing siren, `ManorSurgeBellToll` accelerating haunted doom-bell every `4.6s -> 1.75s`, `ManorSurgeSub` swelling dread bass, and `ManorSurgeHeartbeat` accelerating heartbeat driven by `ManorCurseSurgeProx` / `ManorCurseSurgeUrgency`).
  3. `PixelGame_ContrabandHUD` displays a flashing 16-bit CRT **`!! CURSE SURGE // ESCAPE MANOR !!`** countdown (`Modal = false`) with FP dread tremor in the final `12s`.
  3. At **`0s`** (`v790` permanent seal rules):
     - If **`>= 1` alive player is still inside**: front double doors slam & **jam** (`DoorsJammed = true` — teammates outside or a `Crowbar` pry them open instantly, otherwise hold `[E]` inside), **`CreepyCrawlieMonster:SpawnAtExactPos`** erupts a swarm from `SwarmSpawn_1..3` *(even on Shift 1!)*, and nearby highway monsters are alerted. The moment **0 alive players remain inside** (after escaping or dying, `0.65s` threshold grace), the doors slam & **PERMANENTLY SEAL** (`DoorsPermanentlySealed = true`, `DoorPrompt.Enabled = false`).
     - If **0 alive players are inside at `0s`**: **zero Creepy Crawlies spawn**, and the manor slams **PERMANENTLY SEALED** immediately (`DoorsPermanentlySealed = true`, cannot be reopened).

---

## 4. Shift Timer, Raised Quota & Scaling Corporate Audit Countdown (`ShiftService`, `ShiftController`)
- **Extended Shift Timer (`8–10+` min):** `420 + #stops * 40 + hauntedCount * 50` (Shift 1 = `640s` = **`10m 40s`**).
- **Raised Quota (Mandating Contraband):** Shift 1 = **`$750`**, Shift 2 = `$950`, Shift 3 = `$1,150`, Shift 4 = `$1,550`, Shift 7 = `$2,350` × Double-Down multiplier.
- **Scaling Corporate Audit Sell-Off Countdown (Purge Redesign):**
  - Returning to Depot short of Quota no longer triggers instant Purge. Instead, **`CorporateAuditActive = true`** launches a **`75s` base + `15s` per extra manor above 2** countdown (`75s` on Shifts 1–3, `90s` on Shifts 4–6, `105s` on Shifts 7–9, `120s` on Shifts 10+).
  - During Audit: depot loitering timer pauses, `ToggleReady` (starting next shift) is blocked, depot lights pulse warning crimson, and `PixelGame_ShiftHUD` displays `CorporateAuditBanner` (`TIME LEFT` + remaining `$` shortfall).
  - Selling Contraband or Bio-Salvage on `ChuteShop`'s **`SELL LOOT / BIO`** pad calls `ShiftService:AddQuotaRevenue`, crediting **both Team Cash AND Shift Quota** — the moment `QuotaEarned >= QuotaTarget`, Corporate Audit **cancels immediately** and unlocks the Quota Terminal!
  - Only if the Audit countdown hits **`0s`** still under Quota does `triggerQuotaDefaultLiquidation` ignite the Corporate Purge.
