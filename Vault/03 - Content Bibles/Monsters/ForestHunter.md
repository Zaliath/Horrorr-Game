---
type: monster
status: live
place: main
killable: false
model: ReplicatedStorage.Assets.Monsters.Monster7_ForestHunter
tags:
  - type/monster
  - status/live
  - place/main
updated: 2026-12-02
---

# ForestHunter (`Monster7_ForestHunter` — Deep-Forest Boundary Herder)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.ForestHunter`, `ForestHunterController`

## Overview & Model
- **Model:** `Monster7_ForestHunter` (8 bones, 108 parts) — tall (`~11.5` studs) moss-shrouded antlered Wendigo/Leshy entity with Neon eyes (amber-white stalking → crimson aggro) and elongated blood-red claws.
- **Trigger:** On-foot player wanders deep into the woods (`> 180` studs from both nearest procedural road cell AND `DeliveryVan`, outside `StartArea`). Blocked inside [[Wulver]]'s 95-stud Sanctuary!
- **Atmosphere Cues:** While stalking (`85–115` studs out), rain & ambient music duck toward eerie silence and flashlights flicker. If unobserved for `4.5s`, creeps `22–28` studs closer with a twig-snap cue. Loud gunshots also pull it closer.

## Aggro & Counterplay (`ForestHunterSpotted` remote)
- **Aggro:** Direct look (`LookVector` dot `> 0.65`, or `> 0.58` with flashlight) or closing within `32` studs triggers a screech and `24` studs/s charge (`-30` HP claw swipe + client-applied `ForestHunterKnockback` herding player back toward the road/van).
- **Escape:** Immediately retreats and dissolves into fog once the player reaches road (`<= 42` studs), van (`<= 35` studs), `StartArea`, or any vehicle seat.
- **Weapons:** Resists body spray (`0.25×`), retreats on **glowing-eye weak-point shots**, and can be snared for **`4.6s`** by a **Bear Trap**.
- **BioSalvage:** `Part_WendigoAntler`.
