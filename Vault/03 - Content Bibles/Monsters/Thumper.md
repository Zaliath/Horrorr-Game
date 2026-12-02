---
type: monster
status: unscripted
place: main
killable: TBD
model: ReplicatedStorage.Assets.Monsters.Monster13_Thumper
tags:
  - type/monster
  - status/unscripted
  - place/main
updated: 2026-12-02
---

# Thumper (`Monster13_Thumper`) — Model Built, Unscripted

Back to [[Monsters Index]] · Backlog: [[Active Backlog & Roadmap]]

## Current Asset Status
- **Studio Model:** `ReplicatedStorage.Assets.Monsters.Monster13_Thumper` (`257` parts, `15` rigged `<BoneName>Pivot` joints).
- **Code Status:** **Not yet scripted** (no server AI module in `ServerStorage.Modules.Monsters` and no client controller yet).

## Design Ideas / Next Steps
- [ ] Define spawn trigger, shift gate, and distinct audio/counterplay mechanic (so it doesn't overlap with existing 16 monsters).
- [ ] Wire `ServerStorage.Modules.Monsters.ThumperMonster` + `ThumperController` + `MonsterService` + `BestiaryDefs` + Wrist PDA Admin spawner + BioSalvage drop.
