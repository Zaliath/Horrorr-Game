---
type: monster
status: live
place: main
killable: false
model: ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker
tags:
  - type/monster
  - status/live
  - place/main
  - killable/no
updated: 2026-12-02
---

# Colossal Chaser (`ChaseMonster` / `Monster6_Skinwalker`)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.ChaseMonster`, `ChaseMonsterController`

## Overview & Model
- **Model:** `Monster6_Skinwalker` (17 bones, 154 parts) — colossal broken-legged crawler dragging itself behind `DeliveryVan` via world-space 2-bone environment-grabbing IK arms + Verlet ragdoll legs.
- **Audio:** `Roar_ColossalChaser` (`rbxassetid://83130791901616`) + adaptive storm surge (`RainController` squalls, `AudioController` crickets cut dead silent & high-tension pursuit score).

## Spawn Triggers
Spawns if players:
- Stand still too long (`22s`)
- Take too long without delivering (`70s` or `<= 35s` shift time left)
- Enter `Return` phase with incomplete deliveries
- Hit the `Middle` variant of [[Hitchhiker]] (`TriggerChaseMonster(75)`)
- Boosted pressure under `ColossalGrounds` contract (`+65%` payout)

## Counterplay
- **100% Unkillable (body immune).**
- **Boost `[Q]`** and **Horn `[H]`** (`SonicHorn` multi-charge stun) knock it back and break free during the `1.0s` `"Grabbing"` lift.
- **Sniper / Flintlock Eye-Shot:** Brief `1.45s` flinch on `10s` cooldown.
- **Flip Van button is blocked** during `ChaseState == "Ramming"`.

## Van Swallow & 5 On-Foot Finishers
If it catches the van and players fail to break free, it shoves `DeliveryVan` down its throat (`Swallowing` → `Swallowed`, `VanSwallowed = true` until Revive / shift reset / `chasemonster clear`), ejects occupants onto the asphalt, and hunts survivors on foot at `58` studs/s cycling **5 finishers**:
1. **`SkyDevour`** — Snatches player with one giant hand, hurls them ~70 studs into the air ragdolling, tilts skull straight skyward (`headLookY ≈ 0.998`, jaw `94°`), and slams jaws shut as they fall in.
2. **`PalmSlam`**
3. **`FastballThrow`**
4. **`RipApart`**
5. **`AsphaltDrag`**
