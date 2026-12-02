---
type: monster
status: live
place: main
killable: true
model: ReplicatedStorage.Assets.Monsters.Monster17_ProgenitorCrawlie
tags:
  - type/monster
  - status/live
  - place/main
  - system/contracts
updated: 2026-12-02
---

# ProgenitorCrawlie (`Monster17_ProgenitorCrawlie` — The Progenitor / Midnight Spider)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.ProgenitorMonster`, `ProgenitorController` · Remotes: `ProgenitorAction`, `ProgenitorFX`

## Overview & Habitat
- **Model:** `Monster17_ProgenitorCrawlie` (`6` parts).
- **Native Habitat:** `BackFogBarrier` — spawns inside the trailing fog, leaps out at lingering players, and pursues aggroed prey out of the fog.
- **Contract Expansion (`Contract_MidnightBrood`):** Enables spawning *outside* the fog (under-van shadows, snuffing porch/house lights, dark treeline).

## Tiered Light Counterplay
- **In Shadow:** Moves faster and carries heavy shadow armor (`0.35×` damage taken).
- **Tier 0 Basic Flashlight:** Forces rim-flanking (does not strip armor).
- **Tier 1–2 Flashlight & Van Headlights:** Sears, slows, and strips shadow armor (**`1.35×` damage taken**).
- **Tier 3 `UVAnomalyLight` & Road Flares:** Blinds, forces retreat (**`1.65×` damage taken**), and loosens latched grip!

## Body-Climb Corruption Mechanic
Instead of scattering on hit, it climbs directly onto prey:
- **1 Latched:** Slows victim + `+10%/s` corruption.
- **2 Latched:** Pins victim to their knees + `+28%/s` corruption.
- **3+ Latched:** Overwhelms + `+58%/s` corruption → hitting **`100%`** vanishes the victim into a permanent **Thunderbolts Void Smudge**!
