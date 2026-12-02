---
type: monster
status: live
place: main
killable: false
model: ReplicatedStorage.Assets.Monsters.Monster12_Wulver
tags:
  - type/monster
  - status/live
  - place/main
  - monster/passive
updated: 2026-12-02
---

# Wulver (`Monster12_Wulver` — Rare Passive River-Sanctuary Ally)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.WulverMonster`, `WulverController`

## Overview & Model
- **Model:** `Monster12_Wulver` (`154` parts).
- **Spawn Odds:** Rolls once per shift with **`1-in-10` (`10%`)** chance (`SpawnOddsDenom = 10`).
- **Habitat:** Spawns deep in the forest along a procedural river (`BridgeRiverExtension` / `BridgeWaterChannel`) with a fishing pond, mossy rock (`Wulver's Stane`) piled with coalfish, and a campfire whose flickering light and tall rising smoke column can be spotted from the highway!
- **Chunk Safety:** `ChunkBuilder` respects `Workspace` attributes `WulverActive` & `WulverSanctuaryPos` (keeps a `34`-stud tree-free clearing around him).

## Passive Sanctuary Mechanic
- **100% Passive — never attacks players.**
- Projects a **`95`-stud Sanctuary** (`SanctuaryRadius = 95`, `DiscoveryRadius = 4`) around himself that **blocks [[ForestHunter]], [[CreepyCrawlies]], and [[Fogwardens]]** from spawning or stalking nearby!
