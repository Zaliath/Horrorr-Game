---
type: monster
status: live
place: main
killable: false
model: ReplicatedStorage.Assets.Monsters.Monster1_FogWardens
tags:
  - type/monster
  - status/live
  - place/main
  - killable/no
updated: 2026-12-02
---

# Fogwardens (`Monster1_FogWardens`)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.FogMonster`, `FogMonsterController`

## Overview & Model
- **Model:** `Monster1_FogWardens` (9 bones, 290 parts) — 3 distinct shadowy figures + 6 rising grasping hands inside the trailing `BackFogBarrier` (`Workspace.FogMonster3D`).
- **Audio:** `Roar_StareFogPhantom` (`rbxassetid://125843600637212`).
- **Zones (relative to `BackFogBarrier`):**
  - Layer 1 (`<= 55` studs): Eerie whispers.
  - Layer 2 (`<= 30` studs): Pacing silhouettes inside the mist.
  - Layer 3 (`<= 14` studs and up to `60` studs deep past `BackFogSheet_1`): Grasping hands gently shove on-foot players north toward the road/van (`FogWardenKnockback`). Blocked inside [[Wulver]]'s 95-stud Sanctuary.

## Counterplay (`FogFlash` remote)
- **100% Unkillable.**
- **Flashlight `[F]`**, **Road Flare**, or **Horn `[H]`** scatters them for `4.5s`.
