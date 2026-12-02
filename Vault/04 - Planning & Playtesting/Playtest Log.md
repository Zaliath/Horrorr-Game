---
type: planning
status: live
place: main
tags:
  - type/planning
  - status/live
  - place/main
updated: 2026-12-02
---

# Playtest Log

Back to [[00 - Dashboard]] · Template: [[Template - Playtest Note]] · Related: [[Van & Physics Gotchas]] · [[Streaming, Collision & Creative Rules]]

Log dated playtest observations, clip findings, root causes, and verified fixes so regressions never come back.

---

## 2026-12-02 — Forest Overhaul, Pop-In & 3rd-Person Chase Cam (`v722` → `v728`)
- **What Worked Great (`v722`):**
  - Full 11-asset custom forest pack (`Tree_HorrorPine_Sagging`, `Tree_GnarledOak_Mossy`, `Tree_SnappedHollow_Lichen`, `Tree_DeadwoodSpire_Bent`, 14-blade 3D grass tufts, arched woodland ferns, `Prop_BrambleBush_Dead`-cored briar shrubs, mossy boulders, rotted shelf-fungi logs, rusted barbed wire fences, crooked trail signs), wet shoulders/puddles, moonlit `Atmosphere`, volumetric light cones, cricket silence cut near [[SpireStalker]]/[[Colossal Chaser]], and live Wrist PDA `ForestQuality` (`Low`/`Medium`/`High`/`Ultra`).
- **Issue 1 — Trees popping in right next to the moving van (`v722` clip):**
  - *Root cause:* `UltraTreelineOcclusionPool` (`UltraTreelineCount = 14`) was teleporting 159-part pine trees `24–162` studs in front of the van, and `Workspace.StreamingMinRadius` was only `64`.
  - *Regression to never repeat (`v724`):* Rebuilding prefabs with fewer parts + a rotated `Cylinder` `PrimaryPart` laid every tree sideways and made foliage look primitive. **Completely reverted in `v726`** — restored all 11 original detailed v722 prefabs upright (`0` sideways trees across 548 spawned trees) while keeping `UltraTreelineCount = 0`.
- **Issue 2 — 3rd-Person Van Chase Camera moving weird / zooming in & snapping back (`v726` clip):**
  - *Root cause:* `VanController` started its occlusion raycast inside the cargo bay (hitting `workspace`-parented `DeliveryBox`es whenever they slid during braking/acceleration, plus thin roadside poles) AND lerped `chaseCurrentPos` in world space (`dt * 12`) causing speed/FPS rubber-banding.
  - *Verified Fix (`v728`):* Roof-origin (`Y + 8.0`) occlusion ray excluding `DeliveryBox`es / players / thin poles + van-locked relative offset arm with exponential damping (`BindToRenderStep` at `Camera + 2`). Verified with 4 cargo boxes at highway speed: `minD = 34.29`, `maxD = 35.27`, **`maxJump = 0.098 studs`**, **`0` jolts**.
- **Issue 3 — Grass & roadside decorations spawning too close (`v726` clip):**
  - *Verified Fix (`v728`):* Raised `Workspace.StreamingMinRadius` to **`512`**, set `ModelStreamingMode = Atomic` on all 14 forest trees/props/houses/landmarks, and pushed `ForestAtmosphereController` foliage spawn bands deep into the fog (`165–235` Med, `185–280` High, `205–325` Ultra) with behind-camera culling (`> 72` studs behind). Verified `246/246` Ultra slots active with all 36 recycled driving slots spawning at **`211–328` studs** ahead (**`0` close pop-ins under 160 studs**) and **`0` console errors**.

---

## 2026-12-01 — SpireStalker Custom Audio & Rig Polish (`v686` → `v690`)
- Wired all 5 custom uploaded [[SpireStalker]] audio IDs (`Roar`, `TreeLeap`, `JointCreak`, `Step`, `VanSlam`) into `ReplicatedStorage.Assets.Sounds` (see [[Asset Folders & ID Ledger]]).
- Verified 4-leg ground-pinned IK pilot, animation skinning, zero-fling forest drag, Shift 4+ flashlight frenzy, and Frustrated Van Retreat.
