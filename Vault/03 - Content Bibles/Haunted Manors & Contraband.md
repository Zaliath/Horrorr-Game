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

> Shipped in **`v783`** (`"The game part"`, `placeId: 93445054108906`). Transforms Graveyard Express from pure roadside porch-drop driving into a high-stakes **drive → deliver → breach 2-story haunted estates → loot Cursed Contraband under a 35s Curse Surge → survive cursed haul back to depot → sell on `ChuteShop` `SELL` pad to clear Quota / cancel Corporate Audit** loop.

---

## 1. Two Walk-Inside 2-Story Haunted Manors (`ReplicatedStorage.Assets.HauntedManors`)
Both manors use `ModelStreamingMode = Atomic`, `PrimaryPart = ManorRoot` (`Y = 1.00`, foundation bottom `Y = 0.00`), hollow exterior perimeter cornices (so the 2-story atrium and staircases are completely open), swinging/jammable double front doors (`FrontDoors.FrontDoorL/R` with `RelClosedCF`/`RelHingeCF`/`SwingSign`), `InteriorDropTable.ManorDropPad`, `ManorLights`, and `ManorMarkers` (`ContrabandSpot_1..6`, `SupplySpot_1..6`, `SwarmSpawn_1..3`).

| Template | Estate Name | Dimensions | Interior Highlights |
| --- | --- | --- | --- |
| **`Manor_A_GrandFoyer`** | **Blackwood Estate** | `88 × 56 × 73.6` studs | 2-story vaulted atrium, crimson damask wallpaper, mahogany floors, central split grand staircase to dark-navy carpeted mezzanine gallery with balustrade, hanging brass chandelier, framed oil paintings, ground-floor bookcases & `InteriorDropTable`. |
| **`Manor_B_HearthLodge`** | **Ashvale Manor Lodge** | `92.2 × 50 × 73.6` studs | Warm wood-slatted 2-story cathedral hall, glowing brick fireplace hearth, crimson lodge rug, grand red-carpeted staircase, side dining parlour with animated spinning ceiling fan (`ManorCeilingFanHub`), dual chandeliers, and timber upper gallery. |

### Procedural Placement & Scaling (`ProceduralRoadGraph`, `ChunkBuilder`, `ForestAtmosphereController`)
- **Manor Scaling:** `2` Haunted Manors on Shifts `1–3` → `3` on Shifts `4–6` → `4` on Shifts `7–9` (`2 + math.floor((shift - 1) / 3)`).
- **Hybrid `INSIDE DROP` Stops:** `1–2` mandatory shift delivery stops per shift are promoted to walk-inside Haunted Manors (`InteriorDropTable.ManorDropPad`); extra manors on Shift `4+` spawn as optional roadside loot estates. [[PorchMonster]] skips Haunted Manors.
- **Lot Clearance & Signage:** Spawned `82` studs lateral off the road with a `64`-stud tree-free clearing (`78`-stud hill clearing), gravel `ManorDrivewayWalk`, lit Victorian `ManorEstateSign`, and full-footprint grass suppression (`FootprintHalfX`, `FootprintHalfZ`, `BBoxOffsetZ` in `ForestAtmosphereController`).

---

## 2. Four Cursed Contraband Artifacts (`ContrabandDefs` / `ContrabandService`)
Each spawned Haunted Manor places **`2–3` Contraband items** in `Workspace.ContrabandItems` *(survives highway chunk despawn when hauled in `DeliveryVan`!)* plus **`3–5` indoor supplies** (`AA Batteries`, `Stale Rad-Cola`, `Canned Rations`, `Stashed Cash`). Full Blender 5.3 sources & Cycles previews live in `Horrorr-Game/Assets/HauntedManors/`.

| Item ID | Name | Base Value | PEAK Weight | Active Carry / In-Van Curse & Counterplay |
| --- | --- | --- | --- | --- |
| **`Contraband_CursedClock`** | Cursed Mantle Clock | `$240` | `+10` | Periodically chimes loudly (`14–21s`) → builds nearby Fear (`+8`) and lures monsters (`ReportGunshotNoise`). Press **`[R]`** (carried or loose) to muffle for `38s`. |
| **`Contraband_HauntedRadio`** | Haunted Static Radio | `$285` | `+8` | Broadcasts distorted `AudioTextToSpeech` DSP whispers (`18–26s`), flickers van headlights, drains `-2` van fuel, and builds Fear (`+6`). Press **`[R]`** to smack/mute for `42s`. |
| **`Contraband_BioVial`** | Unstable Bio-Vial | `$340` | `+9` | **Fragile:** throwing (`[LMB]`) or hard van crashes (`Δv >= 34`) crack it (`-25%` value per crack) or shatter it on hit 2 into a toxic Fear mist (`+30` Fear + green mist burst). Drop gently with **`[G]`** or carry via PDA Tether. |
| **`Contraband_HeavySafe`** | Heavy Corporate Safe | `$460` | `+28` | Massive PEAK carry weight AND reduces `DeliveryVan` acceleration & top speed (`ContrabandWeightPenalty` `+0.14` per safe in cargo). |

- **Controls & Compatibility:** `[E]` pick up (`CarryAnimController` + FP lowered offset), `[G]` drop, `[LMB]` toss, `[R]` muffle/mute; 100% compatible with **`TetherGrabService`/`TetherGrabController`** (`TetherContrabandWeight`), **`DeliveryVan` moving cargo ownership (`VanDrive`)**, and **`ChuteShopService` `SELL LOOT / BIO` pad**.

---

## 3. 35-Second Curse Surge & Escalated Loop (`ContrabandService`, `CreepyCrawlieMonster`)
- Lifting the **first** Contraband inside any Haunted Manor triggers its **`35s` Curse Surge**:
  1. Warm sconces & chandeliers blow out with spark bursts into erratic crimson emergency flicker.
  2. `PixelGame_ContrabandHUD` displays a flashing 16-bit CRT **`!! CURSE SURGE // ESCAPE MANOR !!`** countdown (`Modal = false`) with FP dread tremor in the final `12s`.
  3. At **`0s`**: front double doors violently **slam shut & jam** (`DoorsJammed = true` — teammates outside or a `Crowbar` pry them open instantly, otherwise hold `[E]` inside), **`CreepyCrawlieMonster:SpawnAtExactPos`** erupts a swarm from `SwarmSpawn_1..3` *(even on Shift 1!)*, and nearby highway monsters are alerted.

---

## 4. Shift Timer, Raised Quota & Scaling Corporate Audit Countdown (`ShiftService`, `ShiftController`)
- **Extended Shift Timer (`8–10+` min):** `420 + #stops * 40 + hauntedCount * 50` (Shift 1 = `640s` = **`10m 40s`**).
- **Raised Quota (Mandating Contraband):** Shift 1 = **`$750`**, Shift 2 = `$950`, Shift 3 = `$1,150`, Shift 4 = `$1,550`, Shift 7 = `$2,350` × Double-Down multiplier.
- **Scaling Corporate Audit Sell-Off Countdown (Purge Redesign):**
  - Returning to Depot short of Quota no longer triggers instant Purge. Instead, **`CorporateAuditActive = true`** launches a **`75s` base + `15s` per extra manor above 2** countdown (`75s` on Shifts 1–3, `90s` on Shifts 4–6, `105s` on Shifts 7–9, `120s` on Shifts 10+).
  - During Audit: depot loitering timer pauses, `ToggleReady` (starting next shift) is blocked, depot lights pulse warning crimson, and `PixelGame_ShiftHUD` displays `CorporateAuditBanner` (`TIME LEFT` + remaining `$` shortfall).
  - Selling Contraband or Bio-Salvage on `ChuteShop`'s **`SELL LOOT / BIO`** pad calls `ShiftService:AddQuotaRevenue`, crediting **both Team Cash AND Shift Quota** — the moment `QuotaEarned >= QuotaTarget`, Corporate Audit **cancels immediately** and unlocks the Quota Terminal!
  - Only if the Audit countdown hits **`0s`** still under Quota does `triggerQuotaDefaultLiquidation` ignite the Corporate Purge.
