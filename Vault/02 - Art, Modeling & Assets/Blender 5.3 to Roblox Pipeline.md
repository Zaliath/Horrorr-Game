---
type: art
status: live
place: both
tags:
  - type/art
  - status/live
  - place/both
  - pipeline/blender
updated: 2026-12-02
---

# Blender 5.3 → Roblox Asset Pipeline

Back to [[00 - Dashboard]] · Related: [[Visual Style, Palette & Scale]] · [[Asset Folders & ID Ledger]] · [[Streaming, Collision & Creative Rules]]

Mandatory checklist for every Blender (`bpy`) modeling, texturing, rigging, and Roblox import pass.

---

## 1. Scale, Orientation & Transforms
- **Roblox Scale Ratio:** `1 stud = 0.28 meters` (standard Roblox player reference height = `1.65 m` / `~5.5` studs).
- **Origin & Facing:** Object origin strictly at **bottom-center `(0, 0, 0)`**, facing **`-Z` forward**.
- **Transforms:** Always apply Location, Rotation, and Scale (`bpy.ops.object.transform_apply`) before export.
- **Bounds Check:** Always verify existing workspace bounds (doorways, van cab interior, player rigs, porch offsets) before sizing new assets so models never clip.

## 2. 4-Phase "Blockout-to-Detail" Modeling Rule
Never generate complex organic shapes in one unverified pass:
1. **Phase 1 — Blockout:** Primitive bounding box & measurable proportion check.
2. **Phase 2 — Silhouette:** Primary extrusions, limbs, tapers, and curves via `bmesh`.
3. **Phase 3 — Horror Detail:** Measurable wear, sag depths, `5–15°` crooked offsets, jagged splinters, and **`5–12°` left/right asymmetry** to break unnatural mirror symmetry (avoid vague words like "creepy" — drive geometry with concrete numbers).
4. **Phase 4 — Cleanup & Verify:** Recalculate normals outside, delete loose/stray vertices, purge orphan datablocks (`bpy.ops.outliner.orphans_purge`), verify polycount, render preview, and export.

## 3. Topology, Polycount & UV / PBR Baking
- **Polycount Cap:** Keep every individual mesh strictly under **`8,000–10,000` triangles** to prevent Roblox import failures.
- **UVs:** Smart UV Project (`island_margin = 0.02`).
- **Single UV Atlas for Multi-Color Props:** Bake multi-material Blender props onto one `512×512` or `1024×1024` UV palette atlas with subtle grain per swatch (avoids flat-color moderation rejections and keeps props as a single clean `MeshPart` with one `TextureID`).
- **CRITICAL Blender 5.3 Roughness `.pack()` Fix:**
  - Never call `.pack()` directly on an in-memory `bpy.data.images.new()` roughness buffer right after `.save()` — Cycles can pack an empty/0.0 buffer, making dark matte meshes render like mirror-glossy chrome!
  - **Always:** save the PNG to disk → remove the in-memory image → reload via `bpy.data.images.load()` → set `colorspace_settings.name = 'Non-Color'` → call `.pack()`.
  - Keep matte horror surfaces high roughness (`>= 0.78`) and zero metallic (`0.0`) unless explicitly corroded steel/glass.

### Retro / PS1 Low-Poly UV Stacking & Painted AO Techniques
- **Lean Silhouettes:** Model props at real-world scale (`0.5m`–`2m`), use 6–8 vertex cylinders for handles/lamp bases/shades, isolate (`/`) and **delete all hidden back & top faces**, and clean Boolean cuts back into clean quads (`J` join + `X > Dissolve Edges`).
- **Unwrap Order:** Always **`Ctrl+A > Apply Scale` BEFORE unwrapping**. Unwrap tapered cylinders (lamp shades, vents, pipes) as straight cylinders **first**, then taper afterward so UV islands stay clean distortion-free rectangles.
- **Stretch & Texel Parity:** Check `UV Editor > Overlays > Display Stretch` (keep deep blue) and avoid zooming/orbiting between `Project From View` unwraps so texel density matches across every side.
- **Atlas Efficiency:** Stack & mirror identical UV islands (`Snap > Vertex` + `Mirror Y`) to multiply effective pixel density on `128×128`–`512×512` sheets, allocate focal zones (keypads, dials, faces) extra space (e.g., `64×64 px`), and paint **`>= 1 px` bleed** past UV borders to prevent white edge seams.
- **Matte Retro Shading & Painted AO:** Set `Image Texture` Interpolation = **`Closest`**, `Roughness = 1.0`, `Specular = 0.0`. Paint baked ambient-occlusion/overhang shadows directly into albedo via `Texture Paint` (`Solid > Flat` shading, **Paint Mask**, dark gray `Strength = 0.3` `Blend = Multiply`, `Fill > Gradient > Line` + `Alt` for crisp 90° overhangs) — and always click **`Image > Save`** (saving `.blend` does NOT save modified external images!).
- **Roblox Bilinear Mipmap Defense:** Roblox `MeshPart.TextureID` applies bilinear filtering; upscale `128×128` crisp pixel art via **Nearest Neighbor** (e.g., to `512×512`) before upload so retro pixels stay razor sharp.
- **Inner-Glow Lamp Trick:** In Blender previews use `Geometry.Backfacing` → `Mix Shader` (`Emission 1.0` outer vs `7.0` inner); in Roblox recreate with an inner `Neon` bulb + low-range warm `PointLight`.

## 4. Export & Studio Import Standards
- **Preferred Format — Lightweight JPEG-Backed `.fbx` Packs (`~600–750 KB`):**
  - Export `.fbx` with `scale_units = 'FBX_SCALE_NONE'`, `global_scale = 1.0`, `add_leaf_bones = False`, `path_mode = 'COPY'`, `embed_textures = True`.
  - Avoid `3.5+ MB` uncompressed-PNG `.glb` files — they silently time out in Studio's 3D Importer!
- **Studio Import (`Ctrl+M`) in Group Places:**
  - Open Cloud asset upload rejects `groupId` / `userId` under MCP tokens. Use Roblox Studio's built-in **File → Import 3D (`Ctrl+M`)** (switch Creator to Group `382676491` or personal account + grant experience access).
  - After granting asset permissions, **reopen Roblox Studio** to clear negative `403` GPU texture caches.
- **Blender MCP Quirks:**
  - **NEVER call `bpy.ops.wm.read_factory_settings(...)`** — it unloads the live `blender_mcp` addon and severs the MCP socket! Delete objects/collections directly in Python instead.
  - Solo the target collection before calling `look` when multiple assets share `(0, 0, 0)`.
  - Pass individual field names to `get_scene_info` (`location`, `size`, `ground`, `details`, `weights`, `topology`, `settings`) — never category headings. Bypass `get_addon_status` if it raises `No module named 'blender_mcp.config'`.

## 5. Rigging & Animation Conventions in Roblox
1. **Bone-Pivot + `Workspace:BulkMoveTo` (12+ existing monsters):** Pre-built multi-part sculpted `Model`s with transparent `<BoneName>Pivot` joints (`PrimaryPart = Root`), rest arms aligned along `-Z` and trailing legs along `+Z` with identity-rotation pivots so IK is pure `CFrame.lookAt(joint, nextJoint)`.
2. **`Motor6D` + `OrigC0` + `AnimSaves` (`Karnabo`, `R6_Walk`/`R6_Run`):** Store `OrigC0` attribute on every `Motor6D` and save `KeyframeSequence`s under `AnimSaves` (`Idle`, `Walk`, `Suspicious`, `Roar`, `RunAttack`).
3. **Skinned Armature + World-Space 2-Bone Ground-Pinned IK (`SpireStalker`, `Colossal Chaser`, `PhantomSemi`):** Skinned Blender FBX (`Bone` hierarchy) driven procedurally via analytical 2-bone IK + ground raycasts (`sampleSolidGround` ignoring `CanQuery = false` foliage!).

### Blender 5.2+ Weight Painting & Roblox Linear-Skinning Gate
- **Clean Binding & Unbinding:** Parent Mesh → Armature (`Ctrl+P > Armature Deform`: `Empty Groups` for exact manual weights, `Automatic Weights` as a cleanup starting point, or `Envelope Weights` with positive head/tail radii via `Alt+S`). To cleanly reset a broken bind: `Alt+P` (`Clear and Keep Transformation`) → remove `Armature` modifier → `Delete All Groups`.
- **Live Deformation Testing:** Select **Armature first, then Mesh** → **Weight Paint Mode** → **`Alt+LMB` a bone** (updates active bone + pose handle cleanly, unlike clicking the Vertex Groups list) → `R`/`G` to pose live while painting (`F` radius, `LMB` paint, `Ctrl+LMB` erase, `Shift+LMB` smooth, `Ctrl+X` fill, `Alt+B` clipping border).
- **Golden Rule — Lock-All + Unlock-2-Bones + `Auto Normalize`:** Turn ON `Auto Normalize`, lock **every** vertex group first, then unlock **only the 2–3 bones** sharing the active joint so weights never bleed into unrelated bones. *(Avoid `Weights > Smooth` menu operator — it does not cleanly honor `Auto Normalize` compared to brush smoothing or Edit Mode assignment.)*
- **Hybrid Edit Mode Loop Precision:** `Tab` into Edit Mode → `Alt+Shift+LMB` select exact joint edge loops → assign stepped weights (`1.0` core, `0.75 / 0.5 / 0.25` transitions) → `Tab` back to Weight Paint and lightly `Shift+LMB` smooth borders. Bind rigid monster parts (eyes, teeth, tongue, jaw plates) strictly `1.0` to their single parent bone.
- **CRITICAL Roblox Export Check (`Preserve Volume = OFF`):** Blender's `Preserve Volume` (Dual Quaternion) masks candy-wrapper twisting/pinching that **Roblox's Linear Blend Skinning WILL show**! Always pose-test extreme monster bends with **`Preserve Volume` OFF** before exporting `.fbx`, adding extra joint edge loops if low-poly creases collapse.

*Study references: Proj Prod Blender Weight Painting (`C1hKosMk7wc`), Summer 85 PS1 Low-Poly Assets (`5ycmDpYen-4`).*
