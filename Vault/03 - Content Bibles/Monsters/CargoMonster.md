---
type: monster
status: live
place: main
killable: true
model: ReplicatedStorage.Assets.Monsters.Monster5_Cargo
tags:
  - type/monster
  - status/live
  - place/main
updated: 2026-12-02
---

# CargoMonster (`Monster5_Cargo` — Backdoor Gargoyle Imp)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.CargoMonster`, `CargoMonsterController`

## Overview & Model
- **Model:** `Monster5_Cargo` (6 bones, 113 parts) — bat-winged dark green/charcoal gargoyle imp clutching a rusted wrench (`Workspace.CargoMonster3D`).
- **Stage 1 (`Rattling`):** Paces cleanly outside `RearDoors` (`Z >= 16.05`) gripping `RearHandleL`/`R`, locking rear door prompts (`7.5s` if closed, `3.8s` if already open).
- **Stage 2 (`Wrecking`):** Flings rear doors open, leaps into cargo bay, smashes `DeliveryBox`es (`-$45`/box + cardboard debris) or prowls players when bay is empty.

## Counterplay (`CargoDefend` remote)
- **Early Repel (`Rattling`):** Horn `[H]`, Boost `[Q]`, or `[E]`.
- **In-Bay Brawl:** Trigger `[E]` / `CargoFightPrompt` for diving `Tackled` brawl. Telegraphs wrench counters (`CargoCounterTelegraph` / `CargoCounterSeq`, `-14` HP + knockback); mash `[E]` to throw heavy haymakers until `CargoKickReady` enables a Spartan kick launching it onto the asphalt (`KickedOut`).
- **Weapons & Upgrades:** Weak to **Crowbar** (2-hit) and **Shotgun**; `ShockCoil` auto-zaps.
