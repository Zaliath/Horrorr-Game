---
type: monster
status: live
place: main
killable: true
model: ReplicatedStorage.Assets.Monsters.Monster16_Karnabo
tags:
  - type/monster
  - status/live
  - place/main
  - system/contracts
updated: 2026-12-02
---

# Karnabo (`Monster16_Karnabo`)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.KarnaboMonster`, `KarnaboController` · Contract: `Karnabo`

## Overview & Model
- **Model:** Watertight, 100% ToS-safe organic humanoid (`228–229` parts, `5.18 × 7.14 × 4.09` studs, `MinY = 0.000`) dressed in a tattered dark-burlap shoulder poncho + diagonal sash (`Fabric`, zero bare chest warts/bumps), curved brow arches, glowing recessed eyes, floppy ears, wiry scalp hair, seamless 5-segment ringed proboscis trunk + flared lamprey mouth, 5-fingered clawed hands, and 4-toed bow-legs.
- **Rig & Animation:** `19` `Motor6D` joints (`RootJoint`, `Neck`, `TrunkJ1..5`, `Shoulder/Elbow/WristL/R`, `Hip/Knee/AnkleL/R`) with `OrigC0` attributes + `5` `AnimSaves` (`Idle`, `Walk`, `Suspicious`, `Roar`, `RunAttack`) driven at 60 FPS by `KarnaboController` (including left-arm trunk cradling).

## Behavior, Counterplay & Rewards
- **Spawn:** Neutral roadside pedestrian under the **`Karnabo`** Polaroid Contract (or Cmdr `spawnkarnabo`).
- **4-Stage AI:** `Idle`/`Walk` → `Suspicious` → `Roar` → `Chase`/`Attack`.
- **Provocation:** Staring too long, shining flashlight, ramming with the van, or firing a gunshot provokes it.
- **Combat & BioSalvage:** Killable with **headshot crits**; awards **`$165`** BioSalvage corpse value + **`Part_OcularGlobe`** & **`Part_SeveredClaw`** drops!
