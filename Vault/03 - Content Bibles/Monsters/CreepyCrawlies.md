---
type: monster
status: live
place: main
killable: true
model: ReplicatedStorage.Assets.Monsters.CreepyCrawlie
tags:
  - type/monster
  - status/live
  - place/main
updated: 2026-12-02
---

# CreepyCrawlies (`CreepyCrawlie`)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.CreepyCrawlieMonster`, `CreepyCrawlieController`

## Overview & Model
- **Model:** `CreepyCrawlie` (`ReplicatedStorage.Assets.Monsters.CreepyCrawlie`).
- **Audio:** `Roar_CreepyCrawlie` (`rbxassetid://108782678403113`).
- **Triggers:** Natural swarm spawns, loud gunshots (`MonsterService:ReportGunshotNoise`), `IntoTheFog` contract, and `2×` swarm rate under `CrawlieSwarm` contract (`+35%` payout, `+50%` salvage). Blocked inside [[Wulver]]'s 95-stud Sanctuary.

## Counterplay (`CrawlieStomp` / `CrawlieMash` remotes)
- **On-foot stomp (`CrawlieStomp`)**, **Crowbar** (silent melee, also breaks QTE grabs), **Shotgun**, **Bear Trap** (crushes silently), and **Road Flares** (scatter swarm).
- If grabbed, mash QTE (`CrawlieStrugglePrompt` 8-pip bar in `PixelGame_MonsterAlerts`).
- **BioSalvage:** `Part_ChitinCarapace` & corpse extraction in `ChuteShop`.
