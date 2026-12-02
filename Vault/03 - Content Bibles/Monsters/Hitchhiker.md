---
type: monster
status: live
place: main
killable: false
model: ReplicatedStorage.Assets.Monsters.Monster11_Hitchhiker_Middle
tags:
  - type/monster
  - status/live
  - place/main
updated: 2026-12-02
---

# Hitchhiker (`Monster11_Hitchhiker_Middle` / `Shoulder`)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.HitchhikerMonster`, `HitchhikerController`

## Overview & Models
- **Models:** `Monster11_Hitchhiker_Middle` (1 bone, 27 parts) & `Monster11_Hitchhiker_Shoulder` (101 parts) (`Workspace.Hitchhiker3D`).
- **Trigger:** Rare highway encounter while driving fast (`>= 38` studs/s).

## Two Variants (`HitchhikerInteract` remote)
1. **`Middle` (`75%` chance):** Motionless mannequin standing dead-center in the road lane. **Hitting it shatters the windshield and immediately triggers [[Colossal Chaser]] (`TriggerChaseMonster(75)`)!** Swerve cleanly around it.
2. **`Shoulder` (`25%` chance):** Hooded coat & umbrella waiting politely on the right shoulder. Slowing `< 12` studs/s within `26` studs lets them board silently and awards a **`+$150` cash tip** at the next completed delivery stop!
