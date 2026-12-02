---
type: monster
status: live
place: main
killable: false
model: ReplicatedStorage.Assets.Monsters.Monster3_DoorRipper
tags:
  - type/monster
  - status/live
  - place/main
updated: 2026-12-02
---

# DoorRipper (`Monster3_DoorRipper` / `DoorMonster`)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.DoorMonster`, `DoorMonsterController`

## Overview & Model
- **Model:** `Monster3_DoorRipper` (15 bones, 121 parts).
- **Trigger:** Sprints out of the dark left shoulder while driving (`>= 24` studs/s), leaps onto the driver running board, and pries `FrontDoorL` open (`4.0s` `DoorThreatOpenGrace` if door was already open).

## Counterplay (`DoorMash` remote)
- Driver mashes **`[E]` / `[X]`** to haul the door shut while throwing rotating punches and kicks (visible to all co-op players!) that stagger the monster until a final fist-and-boot shove slams the door shut and tumbles it down the road.
- **Upgrades:** `SonicHorn` staggers; `ShockCoil` auto-zaps; mounted `Blade`/`Spike` cleaves on latch.
- **Failure:** Rips driver out onto the asphalt (`-35` HP, `-10s` shift penalty, `DoorRipDragging = true`) while the driverless van keeps coasting (`VanCoastUntil`).
