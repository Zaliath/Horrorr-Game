---
type: monster
status: live
place: main
killable: false
model: ReplicatedStorage.Assets.Monsters.Monster3_Stare
tags:
  - type/monster
  - status/live
  - place/main
  - killable/no
updated: 2026-12-02
---

# StareMonster (`Monster3_Stare` — Rearview Phantom)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.StareMonster`, `StareMonsterController`

## Overview & Model
- **Model:** `Monster3_Stare` (6 bones, 122 parts) — pitch-black dripping shadow silhouette, elongated limbs, hollow pinpoint white eyes, wide jagged toothy grin. Manifests inside the rear cargo bay (`Workspace.StareMonster3D`).
- **Audio:** `Roar_StareFogPhantom` (`rbxassetid://125843600637212`).
- **Behavior:** Advances `1` step every `2.0s` (`Step 1..5`) strictly while unobserved. Reaching `Step 5` deals `-35` HP + `-8s` shift time penalty.

## Counterplay (`StareGaze` remote)
- **100% Unkillable** — bullets cannot kill it.
- Freezes while observed and dissolves after **`4.0s` of continuous gaze**:
  - Driver checking `RearviewMirror` / holding Look Back (`[Ctrl]`/`[Alt]`/`[MMB]`, with subtle steering tension)
  - Viewing Stare-visible `CamMonitor` channels (`CH1`, `CH3`, `CH0`, or placed Rear/Cargo `Camera` modules)
  - Crew shining flashlight or looking directly into cargo bay
- Shows 16-bit Pixel CRT `StareAlertBanner` guiding players to look back or check CCTV.
