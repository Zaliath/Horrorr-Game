---
type: monster
status: live
place: main
killable: false
shiftMin: 3
model: ReplicatedStorage.Assets.Monsters.SpireStalker
tags:
  - type/monster
  - status/live
  - place/main
  - killable/no
  - system/forest
updated: 2026-12-02
---

# SpireStalker (`SpireStalker` — Unkillable Forest Abductor)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.SpireStalkerMonster`, `SpireStalkerController` · Source: `Assets/SpireStalker/`

## Overview & Model
- **Model:** Custom Blender 5.3 skinned FBX (`3.2×` scale = `21.4 × 23.6 × 24.4` studs) — towering 4-legged arachnid horror with matte charred skin, crooked fluted black spire cranium, 3D hollowed-eye cracked bone-pale face mask lit by a tight ghostly `SpireFaceLight`, wild cheek hair wisps, and splayed 5-talon skeletal hands.
- **Animation:** 19-bone skinned spider armature driven by procedural world-space 2-bone ground-pinned spider IK (`sampleSolidGround` relies on non-queryable foliage!) + uncanny sideways head-cocking & micro-twitches. Also supports **Admin Wrist PDA 4-leg IK Pilot**.
- **Environment Hooks (`ActiveSpireStalker` tag):**
  - `ForestAtmosphereController`: Interactive branch shudder & canopy leaf bursts when stalking or `TreeLeap`ing nearby!
  - `AudioController`: Cuts `ForestNightCrickets` dead silent while nearby!

## Verified Custom Uploaded Audio (`ReplicatedStorage.Assets.Sounds`)
- `Roar` / `Roar_SpireStalker`: `rbxassetid://138299756689842`
- `TreeLeap`: `rbxassetid://84408344277906`
- `JointCreak`: `rbxassetid://109799169444765`
- `Step`: `rbxassetid://101062873497448`
- `VanSlam`: `rbxassetid://117786614232695`

## Shift Progression & Counterplay (`SpireLightProvoke` / `SpireStruggleMash`)
- **Shift 3 (`Spook` Mode — Stealth Tease):** Prowls and watches the van from the dark treeline. Getting close, shining lights, or shooting makes it crouch and explosively vault up into the pine canopy (`TreeLeap`) before despawning (never attacks on Shift 3).
- **Shift 4+ (`Hunt` Mode — Lethal Forest Abductor):**
  - On Shift 4 Prep, [[Mascots & Corporate Lore#Pip|Pip]] automatically warns the crew across the warehouse.
  - **100% Unkillable:** Getting close (`<= 44` studs), shining flashlights/headlights (`SpireLightProvoke`), or shooting it **enrages** it (bullets never kill it or free grabbed teammates!).
  - **Abduction & Zero-Fling Drag:** Drags caught players deep into the forest dealing **`13 HP / 0.85s`** until the grabbed victim mashes **`[E]` 15 times** (`SpireStruggleMash`) to wrench free.
  - **Frustrated Van Retreat:** Slams (`VanSlam`) and retreats if prey stays safely sealed inside the van.
- **Admin:** Cmdr `spirestalker` + Wrist PDA Admin Panel spawner & pilot.
