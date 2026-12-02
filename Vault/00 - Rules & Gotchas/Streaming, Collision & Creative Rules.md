---
type: rule
status: live
place: main
tags:
  - type/rule
  - status/live
  - place/main
  - system/forest
  - system/map
updated: 2026-12-02
---

# Streaming, Collision & Creative Rules

Back to [[00 - Dashboard]] · Related: [[Contracts, Map & Weather]] · [[Visual Style, Palette & Scale]] · [[Playtest Log]]

---

## 1. Hard Creative Exclusions & User Preferences
- **NO distant wildlife silhouettes, NO glowing animal eyes in the forest, and NO perched/ambient crows.** *(Explicitly excluded across the Forest Overhaul — never re-add!)*
- **Never silently downgrade or simplify `Ultra` model quality to fix lag or pop-in:** The user explicitly wants `Ultra` to stay detailed and visually rich (even if heavier on lower-end devices). Fix pop-in by adjusting **streaming radii, `Atomic` streaming, and far-fog spawn distances** — never by stripping parts off approved prefabs.
- **Strictly ToS-safe character/monster silhouettes:** Keep anatomy clean and Roblox-moderation safe (e.g., [[Karnabo]]'s burlap poncho + diagonal sash, zero bare chest bumps/warts).
- **Matte horror aesthetic:** Strictly `Reflectance = 0` and high roughness on trees, bark, grass, mud, and monster skin (zero chrome/plastic glare). Only intentional wet puddles and window glass get reflections.

## 2. Model Pivot & Uprightness Rule
- **NEVER set a rotated `Cylinder` `Part` as `Model.PrimaryPart`!** When `ChunkBuilder` calls `m:PivotTo(CFrame.new(...) * CFrame.Angles(0, yaw, 0))`, Roblox aligns `PrimaryPart`'s rotated local axis to upright and lays the entire model sideways on the ground (caused the v724 sideways-tree regression).
- Always give multi-part models an **upright, unrotated invisible collider/root `Part` (`UpVector.Y == 1.0`) as `PrimaryPart`** AND set **`model.WorldPivot = CFrame.new(0, 0, 0)`** at bottom-center ground level.

## 3. Collision, Raycast & Shadow Safety Matrix
All decorative ground clutter, client foliage, puddles, mist, beams, and backdrop silhouettes **MUST** have:
- `CanCollide = false`
- `CanQuery = false`
- `CanTouch = false`
- `CastShadow = false`
- `Anchored = true` (and `Massless = true` on client pools)

**Why:** Keeps `DeliveryVan` driving, `TetherGrab` levitation, `CombatService` firearm raycasts, and [[SpireStalker]]'s `sampleSolidGround` raycasts 100% snag-free!

| Category | `CanCollide` | `CanQuery` | `CastShadow` | Notes |
| --- | --- | --- | --- | --- |
| 3D Grass Tufts, Ferns, Briar Shrubs (client pool) | `false` | `false` | `false` | Pooled via `BulkMoveTo` (`FireCFrameChanged`), scale baked once at init |
| Wet Puddles, Mud Patches, Pine-Ridge Backdrop, Mist, Leaves, Beams | `false` | `false` | `false` | Purely visual atmospheric layers |
| Forest Dirt Berms (`ForestBerm`) | `false` | `false` | `true` *(Med+)* | Casts crawling headlight shadows without snagging tires |
| Roadside Trees (`< 95` studs from road center) | `false` *(HorrorKit)* / Trunk only *(Custom)* | Trunk only | `true` *(Rings 1–2)* | Prevents unfair van snags right on the shoulder |
| Deep Forest Trees (`>= 95` studs) & Solid Floor Props (boulders/logs/stumps) | `true` | `true` | `true` *(Rings 1–2)* | Solid blockers + outer `ForestBoundary` wall |
| Client-hidden bunker sub-models (`PipBoxBunker`) | Sync with visible | Sync `CanQuery = visible` | Sync | Prevents ghost-blocking shots aimed at Pip |

## 4. Streaming & Zero Pop-In Standards (`v728`)
- **`Workspace.StreamingMinRadius = 512`**, **`Workspace.StreamingTargetRadius = 1024`** — guarantees all server trees, props, houses, and landmarks load more than 2× beyond the `210`-stud fog horizon.
- **`ModelStreamingMode = Enum.ModelStreamingMode.Atomic`** on ALL 14 multi-part world models:
  - 4 Forest Trees: `Tree_HorrorPine_Sagging`, `Tree_GnarledOak_Mossy`, `Tree_SnappedHollow_Lichen`, `Tree_DeadwoodSpire_Bent`
  - 4 Forest Story Props: `Prop_MossyBoulder_Cluster`, `Prop_FallenLog_ShelfFungi`, `Prop_BarbedFence_Rusted`, `Prop_TrailSign_Weathered`
  - 3 Houses: `House_A_Cabin`, `House_B_Suburban`, `House_C_Ranch`
  - 3 Landmarks: `Landmark_CoveredBridge`, `Landmark_PoliceRoadblock`, `Landmark_BurningWreck`
- **NEVER spawn client-side trees near the player:** `UltraTreelineCount = 0`, `MAX_ULTRA_TREELINE_POOL = 0`.
- **Far-Fog Client Foliage Recycling (`ForestAtmosphereController`):**
  - Recycled 3D grass/ferns/briars MUST spawn strictly in the far-ahead fog band (`165–235` Medium, `185–280` High, `205–325` Ultra) along the upcoming roadside corridor (`±96` studs lateral), with behind-camera culling (`> 72` studs behind while driving/moving).
  - Never write `BasePart.Size` during foliage recycling (bake slot scale once at pool build to avoid spatial-hash stutter).
- **Procedural Map & Pooling Rules (`ChunkBuilder` / `MapService`):**
  - Always restore `part.Size` from `templateBaseSize[assetName]` + `CanCollide` + `CanQuery` when popping pooled meshes.
  - Derive straight-road orientation from `cell.Mask` (`N+S` vs `E+W`), **never** `cell.Dir` (which doesn't exist on `RoadCell`!).
  - Account for `HorrorKit_Houses` `~4.2`-stud porch collision offset (`DeliverPrompt` needs `MaxActivationDistance >= 14`, `RequiresLineOfSight = false`).
