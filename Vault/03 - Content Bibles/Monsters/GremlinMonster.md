---
type: monster
status: live
place: main
killable: false
model: ReplicatedStorage.Assets.Monsters.Monster4_Gremlin
tags:
  - type/monster
  - status/live
  - place/main
updated: 2026-12-02
---

# GremlinMonster (`Monster4_Gremlin` — Dashboard Gremlin)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.GremlinMonster`, `GremlinMonsterController`

## Overview & Model
- **Model:** `Monster4_Gremlin` (7 bones, 81 parts) — spiky-eared green/charcoal scaly gremlin (`Workspace.GremlinMonster3D`).
- **Trigger:** Drops onto `DeliveryVan.Cab.Hood` while driving (`>= 16` studs/s).
- **Effects:** Blacks out headlights, scrambles `TrackerScreen`, and crawls flat on its belly toward the windshield over `15s` (`GremlinCrawlProgress`).

## Escalation & Counterplay
- **Counterplay:** Hard braking or vigorous steering swerves whips its torso & hind legs into mid-air while its claws cling until flung off (`Flung`). `ReinforcedGlass` slows crawl speed; `ShockCoil` auto-zaps it.
- **Breach Failure:** Triggers `BreachWindshield` (`1.85s`: 3 exterior slams progressively cracking `DmgWindshield` `35 → 65 → 90`, then shattering `Cab.Windshield` at `100` with a 36-shard burst), `CabChaos` (`4.5s` van stall), and `EscapeRun` back out into the woods.
