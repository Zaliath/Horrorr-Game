---
type: monster
status: live
place: main
killable: false
model: ReplicatedStorage.Assets.Monsters.Monster2_Window
tags:
  - type/monster
  - status/live
  - place/main
updated: 2026-12-02
---

# WindowMonster (`Monster2_Window`)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.WindowMonster`, `WindowMonsterController`

## Overview & Model
- **Model:** `Monster2_Window` (9 bones, 110 opaque 3D parts; `BulkMoveTo` animation).
- **Spawns:** Pops up outside `SideGlassL` or `SideGlassR` (`WindowApproachSide` → `WindowThreatSide`).
- **Timer:** `9s` intact glass (`+2.5/5/8s` with `ReinforcedGlass`), `4.0s` open door/rolled window, **`2.0s`** when side glass is shattered.

## Counterplay
- **Window Cover (`[Z]` / `[X]`):** Front passenger pulls up protective cover (`WindowCover` remote).
- **Cross-Body Haymakers (`[LMB]` / `ButtonR2` / `ButtonX` → `WindowHit`):** Opposite-hand across-body punches routed below eye level so the near-window arm never blocks first-person sightlines. Passenger can crawl low (`PassengerAssistL`) to help on `"L"`.
- **Upgrades:** `ReinforcedGlass` extends timer; `SonicHorn` staggers; `ShockCoil` auto-zaps; mounted `Blade`/`Spike` cleaves on latch.

## Technical Gotchas
- **Must remain opaque (`Transparency = 0`) outside glass:** Roblox `Glass` hides `SurfaceGui` and semi-transparent parts behind it.
- **Anchor to `WindowJoint<side>.Part0.CFrame * ClosedC0`** (NOT `SideGlass.CFrame`), so rolling down the window doesn't sink the monster into the door panel.
- Bound `"Attack"` door-blocks by `WindowThreatEventTime` (`3.0s`) and `WindowThreatEventSeq` so doors never jam permanently.
