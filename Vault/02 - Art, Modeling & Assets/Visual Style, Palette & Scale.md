---
type: art
status: live
place: both
tags:
  - type/art
  - status/live
  - place/both
  - system/lighting
updated: 2026-12-02
---

# Visual Style, Palette & World Scale

Back to [[00 - Dashboard]] · Related: [[Blender 5.3 to Roblox Pipeline]] · [[UI Placeholders & AssetCatalog]] · [[Contracts, Map & Weather]]

---

## 1. 16-Bit Dithered CRT UI Palette (`AssetCatalog.Colors`)
Inspired by *Papers, Please* / *Buckshot Roulette* / *Signalis* — **Refined Amber-Obsidian + Crimson & Phosphor Green**.
- **Fonts:** `Enum.Font.Arcade` (Headers, KPIs, Timers, Primary Buttons) + `Enum.Font.Code` (Descriptions, Logs, Tax Audits).
- **9-Slice Standard:** `SliceCenter = Rect.new(10, 10, 22, 22)`, `SliceScale = 2`, `ResampleMode = Enum.ResamplerMode.Pixelated`.

| Token | Hex | Usage |
| --- | --- | --- |
| `Obsidian` | `#0A0908` | Deep panel backgrounds, terminal void |
| `DarkPanel` | `#14110F` | Secondary cards & row backgrounds |
| `Charcoal` | `#1F1A16` | Subtle borders, inactive tracks |
| `Amber` | `#FFB000` | Primary corporate HUD accent, headers, `BUY` mode |
| `AmberBright` | `#FFD966` | Hover highlights, active pips, chevrons |
| `Green` | `#38E54D` | Deliveries, `SELL` mode, positive payout, `Ready` status |
| `Crimson` | `#E62E2D` | Critical threat alerts, blinking CRT cursors, damage, Purge |
| `Bone` | `#EFE6D5` | High-contrast body text |
| `Steel` | `#6E685F` | Disabled/secondary frames |
| `MutedText` | `#A59D90` | Subtitles, hints, metadata |

---

## 2. Nocturnal World Lighting & Atmosphere (`MapService` / `ForestAtmosphereController`)
- **Time & Exposure:** `ClockTime = 0.0`, `Brightness = 0.72`, `ExposureCompensation = -0.08`, `GlobalShadows = true`.
- **Specular / Diffuse:** `EnvironmentSpecularScale = 0.22`, `EnvironmentDiffuseScale = 0.35` (keeps surfaces matte and moody).
- **Ambient & Fog:**
  - `Ambient = RGB(16, 23, 30)`, `OutdoorAmbient = RGB(28, 40, 52)`
  - `FogColor = RGB(28, 42, 54)`, `FogStart = 24`, `FogEnd = 210`
- **`Lighting.ForestNocturnalAtmosphere` (`Atmosphere`):**
  - `Density = 0.345` *(breathes up `+0.055` during storms)*
  - `Haze = 2.25` *(breathes up `+0.35` during storms)*
  - `Offset = 0.14`, `Glare = 0.18`
  - `Color = RGB(36, 52, 66)`, `Decay = RGB(16, 24, 34)`
- **`BloomEffect`:** `Threshold = 2.15`, `Intensity = 0.18`, `Size = 16`.
- **Streetlamp / Porch Warmth:** `LAMP_COLOR = RGB(255, 200, 130)` (sodium warm contrast against cold moonlit woods) with translucent `FaceCamera` volumetric light cones on headlights, streetlamps, and porch lights.

---

## 3. Matte Horror Forest Palette & `MaterialVariant`s
Strictly `Reflectance = 0` on all natural organic assets (`Use2022Materials = true`):
- **Custom PBR `MaterialVariant`s (`MaterialService`):** `ForestDampGrass`, `ForestPineNeedleMud`, `ForestGnarledBark`.
- **Color Swatches:**
  - Pine Bark: `RGB(36, 30, 26)` · Oak Bark: `RGB(44, 36, 30)` · Deadwood: `RGB(52, 48, 45)`
  - Pine Boughs: `RGB(18, 34, 26)` / `RGB(14, 27, 21)` · Moss: `RGB(34, 52, 31)` / `RGB(24, 38, 22)`
  - Grass Ground: `RGB(46, 62, 38)` · 3D Grass Blades: `RGB(32, 48, 28)` / `RGB(46, 66, 36)` · Ferns: `RGB(36, 58, 33)`
  - Lichen: `RGB(76, 86, 70)` · Rotted Wood: `RGB(58, 40, 26)` · Shelf Fungi: `RGB(168, 158, 134)` / `RGB(194, 184, 158)`
  - Rusted Metal: `RGB(88, 46, 30)` · Weathered Plank: `RGB(62, 51, 40)` · Faded Trail Paint: `RGB(156, 134, 86)`

---

## 4. Exact World Scale & Measurements Reference
| Feature | Exact Measurement | Notes |
| --- | --- | --- |
| **Roblox Stud Scale** | `1 stud = 0.28 m` | Player height `~5.5` studs (`1.65 m`) |
| **Procedural Cell Size** | `100 × 100` studs | Road & forest chunk grid |
| **Off-Road Ground Top Y** | `0.86` studs (`ChunkBuilder.GROUND_TOP_Y`) | Keeps curbs cleanly climbable |
| **Road Deck Top Y** | `1.11` studs (`ROAD_BOTTOM_Y = 0.26 + 0.85`) | Flush with `Bay_Floor_Apron` |
| **Initial Depot Anchor** | `(-39.12, 1.11, 140.43)` | `StartAreaGround` spans `680 × 540` south of `Z = 140.43` |
| **Contract Drop Archway** | `X = -39, Y = 38.8 → 6.35, Z = 272.4` | Physical wrought-iron ceiling cage drop zone |
| **Forest Border Depth** | `6` cells (`600` studs) per side | Rings 1–2 custom trees + Ring 3–6 dense deadwood + pine-ridge backdrop |
| **Deep-Forest Solid Threshold** | `95` studs from road center | Near-road dead trees non-colliding; deeper trees solid |
| **HorrorKit House Porch Offset** | `~4.2` studs | `DeliverPrompt` needs `MaxActivationDistance >= 14` |
| **TrafficSedan Dimensions** | `8.08 × 5.41 × 17.51` studs (`115` parts) | Right-hand lane center `+11.5` |
| **SpireStalker Scale** | `3.2×` (`21.4 × 23.6 × 24.4` studs) | Looms through swaying 48–50 stud pines |
| **Karnabo Dimensions** | `5.18 × 7.14 × 4.09` studs (`229` parts) | Humanoid roadside pedestrian height |
| **Custom Forest Tree Heights** | `25`–`50.5` studs | Pine `50.5`, Deadwood Spire `47.5`, Gnarled Oak `42`, Snapped Hollow `25` |

---

## 5. Horror Lighting, Fog, Light-Reactive Weather & Built Darkness Techniques
*(Reference toolbox distilled for enclosed horror interiors, dense-fog contracts like `IntoTheFog`, caves/culverts, and flashlight tuning — always preserve the live nocturnal highway baseline above unless intentionally overriding per-biome or contract!)*

- **3 Core Horror Lighting Pillars:** (1) Tightly control the player's visibility bubble, (2) favor cold desaturated blue-gray night rather than pure `0,0,0` black, and (3) make the player's own light source (headlights / flashlight) the star.
- **High-Brightness + Negative-Exposure Contrast Trick:** Dropping `Lighting.Brightness` near `0` produces flat, murky dark lighting with almost no shadow definition. Pairing elevated `Brightness` (e.g., `~4–5`) with negative `ExposureCompensation` (e.g., `-1.8`) + `StarCount = 0` + low `EnvironmentSpecularScale` (`0.22–0.24`) + darker indoor `Ambient` vs `OutdoorAmbient` delivers deep atmospheric darkness **with** crisp moonlit shadow contrast.
- **Classic Fog vs `Atmosphere`:**
  - `Lighting.Atmosphere` overrides classic `FogStart`/`FogEnd` and preserves `300–400`-stud skyline silhouettes (ideal for Graveyard Express's open moonlit highway & colossal [[SpireStalker]] reveals).
  - Removing/disabling `Atmosphere` and switching to tight Classic Fog (`FogStart = 25`, `FogEnd = 65`, cold `RGB(12, 14, 19)`) creates a claustrophobic visibility bubble — ideal for dense-fog contracts (`IntoTheFog`) or enclosed horror zones.
- **Post-Processing & Mobile Screen Hygiene:**
  - Keep `ColorCorrection.Contrast` conservative (`<= 0.2`) with desaturated cold tint (`Saturation ≈ -0.45`) so dark grays aren't crushed into unreadable pure black.
  - Always test **stacked** ambient + chase/damage `ColorCorrection` effects together, and check dark readability on **mobile brightness levels** (mobile displays crush shadows much harder than desktop).
- **Light-Reactive Weather Particles (`RainController` / Mist):** Set `ParticleEmitter.LightInfluence = 0.85` (`LightEmission = 0`, `Brightness ≈ 1.3`) so rain/snow/dust stays near-invisible in darkness and flashes dramatically when caught inside van headlights or flashlight beams (layer fast large distant drops + fine slower close drops).
- **Dual-Light Flashlight Setup:** Pair a focused primary `SpotLight` (`Angle = 75°`, `Range = 40`, `Shadows = true`) with a wide close peripheral spill (`Angle = 150°`, `Range = 13`, `Brightness = 0.75`, `Shadows = true`) so edges softly light nearby walls/shoulders without washing out the corridor ahead.
- **Warm Safe-Zone vs Cold Dread Contrast:** Keep depot interiors, cab glow, and porch lamps warm amber/orange (`LAMP_COLOR = RGB(255, 200, 130)`) against cold blue-gray exterior fog to instinctively telegraph safety vs danger.
- **"Built Darkness" (Flashlight-Proof Caves, Tunnels & Monster Dens):** Stack `~40` thin black non-colliding planes (`CanCollide = false, CanQuery = false, CastShadow = false`) spaced `1` stud apart at `Transparency = 0.89` for smooth volumetric fade, terminated by `1` solid black `Neon` (`0, 0, 0`) cap — completely impenetrable even when players shine a flashlight straight into it.

*Study reference: LuminatiGames Roblox Horror Lighting tutorial (`MR7aLeYlWnA`). Related VFX craft: [[VFX Engineering Bible]].*
