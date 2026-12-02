---
type: art
status: live
place: both
tags:
  - type/art
  - status/live
  - place/both
  - system/vfx
updated: 2026-12-02
---

# VFX Engineering Bible (Blender 5.3 + Roblox Studio)

Back to [[00 - Dashboard]] · Related: [[Blender 5.3 to Roblox Pipeline]] · [[Visual Style, Palette & Scale]] · [[Streaming, Collision & Creative Rules]]

> Linked Antigravity Skill: `graveyard-vfx-engineering` (`C:\Users\justh\.gemini\config\skills\graveyard-vfx-engineering\SKILL.md`).
> Distilled from 5 studied Roblox + Blender VFX tutorials & showcases (`DazMuky` 3D Mesh Tornado, `ghxstying` Big Pillar Explosion, plus `Pew`, `Bread`, and `Hazaze` showcases).

---

## 1. Golden VFX Performance & Safety Rules
- **Client-only execution:** All mesh expansion tweens, `Decal` flipbook loops, shockwave rings, and particles run strictly on the **local Client** (`VFXController`, `CombatVFX`, monster controllers) triggered by lightweight Server `*FX` remotes.
- **Collision/query safety:** Every VFX part MUST be `Anchored = true`, `CanCollide = false`, `CanQuery = false`, `CanTouch = false`, `CastShadow = false`, `Massless = true`.
- **Single-call movement:** Batch animated debris/rings through `Workspace:BulkMoveTo(..., Enum.BulkMoveMode.FireCFrameChanged)` using pre-allocated arrays.
- **`Glass` occlusion rule:** Never place `Enum.Material.Glass` refraction distortion spheres in front of `SurfaceGui`s or transparent monster layers.

---

## 2. Inverted-Normal 3D Mesh VFX (`ghxstying` Method)
1. **Low-Poly Smooth Base:** Start with a **`16`-vertex Cylinder** (not default 32+ tris) or simple `Torus` ring + `Shade Smooth`.
2. **Flip Normals:** `Edit Mode → Mesh → Normals → Flip` (keep `DoubleSided = false` in Studio; untick *Flip Normals* on import). Only interior backfaces render so players see cleanly through pillars/domes from every angle.
3. **Concentric Multi-Shell Depth + Vertex Paint:**
   - Main gradient shell (painted in Blender `Vertex Paint` mode from top/bottom ortho views).
   - Inner bright core shell (`0.5×` width, pure white `HSV = 0, 0, 1`).
   - Outer dark silhouette shell (`1.25×` width, pure black for high contrast against night fog).
   - Slightly stagger Z-scales to eliminate end-cap Z-fighting → `Ctrl+J` join → **Export `.fbx`** (`.obj` loses vertex colors!) → set `Material = Neon` in Studio.

---

## 3. Procedural Shader → Cycles 3D Flipbook Baking (`DazMuky` Method)
1. **Dual-Layer `SpecialMesh` + `Decal` Trick:** Pair two overlapping `SpecialMesh` parts (normal + flipped normals) when you need dynamic Roblox recoloring + scrolling textures + `Bloom`.
2. **Blender Funnel + Node Graph:**
   - Open cylinder → tapered cone → loop cuts → `Shade Smooth` → `Simple Deform (Twist on Z)` → light `Subdivision Surface`.
   - Material: `Blend Mode = Alpha Clip`, `Shadow Mode = None`.
   - Chain: `UV` → `Mapping` (Y Location driver `#frame / -75` for upward vortex flow; `/25` fast, `/100` slow) → `Voronoi` / `Noise` → tight `ColorRamp` → **`Math: Greater Than` (`0.5`, clamped)** → `Mix Shader` (`Transparent BSDF` + `Emission`), plus top/bottom `Gradient Texture` edge masks.
3. **Cycles Batch Bake:** `Cycles` (`Indirect` + `Emit` passes), `Image Texture` node named `bakeTarget` (`< 1024×1024` if flickering), bake `10–25` frames via Python, bulk-import PNGs, and cycle `Decal` IDs client-side.

---

## 4. Multi-Phase Timing & `ParticleEmitter` Tricks
- **Seamless 3-Beat Choreography:**
  1. **Startup (`0.08–0.12s`):** Rapid mesh expansion + initial spark burst.
  2. **Main Climax (`Delay = 0.1s`):** Main inverted-normal mesh + stretched star-streak lines (softens hard mesh edges) + rising `Torus` ring + ground crater debris.
  3. **Lingering Decay:** Longer-lifetime floating embers/ash with gentle upward `Acceleration`.
- **Single `4×4` Sprite Sheet Flipbooks:** Pack color/shape variations into one `4×4` grid texture and set **`FlipbookFramerate = 0`** (locks a random static cell per particle — great for embers, leaves, shards, debris) or **`PingPong`** instead of spawning multiple separate emitters.
- **Cylinder Negative `ShapePartial`:** Use `EmitterShape = Cylinder` with a **negative `ShapePartial`** so sparks spawn cleanly *outside* a van, pillar, or monster bounds rather than trapped inside.

---

## 5. Studied Video Reference Index
| Video | Creator | Type | Key Takeaway Applied |
| --- | --- | --- | --- |
| *Roblox 3D Mesh VFX Guide - Tornado!* (`Ro7cra2v6Yw`) | DazMuky | Full Tutorial (26:49) | Dual-layer flipped `SpecialMesh` + `Decal`, `#frame / -75` UV scroll, `Math > 0.5` Cycles alpha bake, client-side texture loop |
| *how to make big pillar explosion roblox vfx* (`_EciT4WQizk`) | ghxstying | Full Tutorial (21:00) | 16-vert inverted-normal cylinder, concentric Vertex Paint shells (`.fbx`), `0.1s` 2-phase handoff, `4×4` `Framerate=0` flipbooks, negative `ShapePartial` |
| *Wind Moveset \| Roblox Studio VFX* (`-RYr9ZNJPGM`) | Pew | Showcase (1:02) | Ground crater destruction, shockwave rings, debris arcs, refraction distortion |
| *VFX SHOWCASE: Thunder Dragon* (`pXqH8vOZ8X8`) | Bread | Showcase (0:18) | Radiating crater dust, helical projectile motion, trailing ground debris |
| *Frigid Rush \| Roblox Animation and VFX* (`2fwT64lFtao`) | Hazaze | Showcase (0:19) | Blender character animation synced tightly with Studio rush/impact VFX |
