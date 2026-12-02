---
type: monster
status: live
place: main
killable: false
model: ReplicatedStorage.Assets.Monsters.Monster10_PhantomSemi
tags:
  - type/monster
  - status/live
  - place/main
  - killable/no
updated: 2026-12-02
---

# PhantomSemi (`Monster10_PhantomBus` / `Semi` / `Van` — False Headlights)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.PhantomSemiMonster`, `PhantomSemiController`

## Overview & Models
- **3 Shell Variants:** `Monster10_PhantomBus` (13 bones, 252 parts), `Monster10_PhantomSemi` (13 bones, 232 parts), `Monster10_PhantomVan` (13 bones, 220 parts) — weathered vehicle shells with crimson windshields & blazing twin headlight photophores carried high on 6 massive pale fleshy spider-humanoid limbs (`Workspace.PhantomSemi3D`).
- **Audio:** `Roar_PhantomSemi` (`rbxassetid://117384995706556`) + spatial footstep thuds & `BulkMoveTo` asphalt debris.
- **Animation:** Analytical 2-bone spider-arm IK (`LEG_L1 = 9.2`, `LEG_L2 = 15.6`), alternating tripod gait with ground raycasts, damped hull suspension, crouch-to-gallop reveal, and aerial leap choreography.
- **Spawns:** Every `36–58s` (`24–40s` first spawn while driving `>= 24` studs/s) down the van's lane from `260` studs ahead at `102` studs/s. Pauses `TrafficService` sedans (`PhantomSemiActive = true`).

## Counterplay
- **100% Unkillable.**
- **Hold your lane** and blast **Horn `[H]`** or flash **Headlights `[L]`** → it screeches and **vaults cleanly over the van**!
- Swerving off-lane (`> 26` studs) or colliding (`<= 18` studs) stalls the van (`VanStunned` + `-10s` shift penalty).
