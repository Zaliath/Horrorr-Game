---
type: monster
status: live
place: main
killable: true
model: ReplicatedStorage.Assets.Monsters.Monster9_PorchLurker
tags:
  - type/monster
  - status/live
  - place/main
updated: 2026-12-02
---

# PorchLurker (`Monster9_PorchLurker` — The Recipient)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.PorchMonster`, `PorchMonsterController`

## Overview & Model
- **Model:** `Monster9_PorchLurker` (6 bones, 107 parts) — tall gaunt pale humanoid with dark hair, hollow black eye sockets, and wide toothy grin leaning out of delivery house doorways (`Workspace.PorchMonster3D`).
- **Spawn:** `55%` natural chance on `DropoffPad` spawn (scales higher on later shifts).
- **Hazard:** Stepping within `11` studs of the pad without repelling triggers a lunge (`-35` HP + knockback).

## Counterplay (`PorchFlash` remote)
- Aim tactical **Flashlight `[F]`** at the doorway for **`1.2s`** to drive it back inside.
- Throw a **Road Flare** near the porch.
- Blast with **Shotgun** (weak to Shotgun/Flares).
- Or toss the `DeliveryBox` onto `DropoffPad` from `> 11` studs away!
