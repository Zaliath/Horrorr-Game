---
type: rule
status: live
place: both
tags:
  - type/rule
  - status/live
  - place/both
  - system/ui
updated: 2026-12-04
---

# UI & Template Rules

Back to [[00 - Dashboard]] · Related: [[UI Placeholders & AssetCatalog]] · [[Visual Style, Palette & Scale]]

---

## 1. 16-Bit Pixel CRT Reuse Rule
- **Every new or modified 2D UI** must reuse existing pixel assets from `ReplicatedStorage.Assets.PixelUI.AssetCatalog` and Studio templates (`StarterGui.PixelGame_*` in Main Game; `StarterGui.*` in Lobby).
- Always use:
  - `ResampleMode = Enum.ResamplerMode.Pixelated`
  - `AssetCatalog.Fonts.Header` (`Enum.Font.Arcade`) & `AssetCatalog.Fonts.Body` (`Enum.Font.Code`)
  - Exact `AssetCatalog.Colors` keys (`Bone`, `GreenBright`, `Crimson`, `Amber`, etc. — **not** `.Success` or `.TextPrimary`)
  - `ReplicatedStorage.Shared.UITheme` helpers: `WirePixelButton`, `StylePixelButton`, `SetPixelButtonText`, `SetPixelButtonAlwaysAnimate`, `WirePixelRowHover`, `SetPixelPips`, `RegisterBlinkPip`, `PulsePop`, `PlayPixelModalOpen`, `AttachPhosphorSweep`.
- **Placeholder rule:** Do NOT create smooth/rounded procedural GUIs or duplicate uploads. If custom pixel art doesn't exist yet, build a clean retro-CRT fallback and **immediately log it in `UI_PLACEHOLDERS.md` AND [[UI Placeholders & AssetCatalog]]**.

## 2. Template Lifecycle & Layout Rules
- **NEVER `:Destroy()` persistent `StarterGui.PixelGame_*` templates or cloned row templates at runtime** (`Row_Template`, `SectionHeaderTemplate`, `EntryTemplate`, `ManifestRow`, `PaystubModal`, `TerminalReceiptBox`, `WalkieSubtitle`, `CrawlieStrugglePrompt`). Toggle `.Visible = false` / `.Enabled = false` and disconnect `hudConns` instead.
- **Keep shared multi-controller `ScreenGui`s `Enabled = true`:** On `PixelGame_MonsterAlerts`, `PixelGame_Notification`, and `PixelGame_VanImmersion`, toggle individual child frames' `.Visible` so controllers never hide each other's banners.
- **Never overwrite `Position` / `Size` of buttons inside `UIListLayout` containers** (`TabBar`, `TopAlertStack`, `BottomAlertStack`), and ALWAYS set `UIListLayout.SortOrder = Enum.SortOrder.LayoutOrder` with explicit `LayoutOrder` values (default `Name` sorts alphabetically!).
- **Wrap `PlayerGui:WaitForChild("PixelGame_*", 30)` inside `task.spawn` in `:Start()`** — never block `Loader:Start()`, never yield inside `RenderStepped`, and completely delete dead procedural `buildGui` code when wiring templates.
- **Snapshot `TextWrapped` *before* setting `TextScaled = true`:** Enabling `TextScaled` auto-enables `TextWrapped = true`. Keep single-line labels compact (`~16px` height, `MinTextSize >= 5`, `TextTruncate = None`) so labels like `[M] WRIST PDA` don't wrap or ellipsize.
- **Do NOT use `ResponsiveUIController` `UIScale` scaler** (intentionally removed). Use `TextScaled` + `UITextSizeConstraint`; if a widget ever uses `ResponsiveBaseScale`, multiply all `UITheme` hover/pop tweens by it rather than tweening to `1.0`.

## 3. World-Space `SurfaceGui` & Glass Rules
- **Outdoor 3D `SurfaceGui` signage:** Set `ZIndexBehavior = Enum.ZIndexBehavior.Sibling` and explicit `MaxDistance >= 400` (leaving `Global` Z-fights text into black boards; `MaxDistance = 0` culls `FixedSize` signs at ~65 studs).
- **Glass crack / frost overlays:** Keep `LightInfluence >= 0.55` with muted colors (`RGB(205, 225, 238)`) so `Bloom` glare doesn't wash out monsters behind glass.
- **Never render monsters/VFX behind `Enum.Material.Glass` using `SurfaceGui` or `Transparency > 0` parts:** Roblox `Glass` completely occludes both! Always use opaque (`Transparency = 0`) 3D geometry outside the glass.

## 4. Protected Procedural / Reverted UIs (DO NOT Pixel-Overwrite!)
These elements were intentionally kept or reverted per user design:
1. **`DeathScreenGui` (`DeathScreenController`):** Reverted procedural P.A.R.A.L.L.A.X. CRT terminal (`Phase0Intro` oscilloscope, `Phase1Terminal` PowerShell typewriter, 4-quadrant `Phase2Overview`, `SpectatorOverlay`).
2. **Smooth Calibrated Gauge Bars (keep pre-overhaul smooth style — do NOT convert to chunky pips):**
   - `PixelGame_Stamina` (`BarTrack` / `StaminaFill` / `DrainGhost` / `SliderThumb` / `RecoveryTick`)
   - `PixelGame_Speedometer` (`BoostTrack` & `FuelTrack`)
   - `PixelGame_WristPDA` (`Page_Status.ECGCard.HpTrack`)
   - `PixelGame_MonsterAlerts` (`ChaseBanner.MeterBg` & `DoorMashHUD.MashBarFrame`)
3. **Fullscreen optical/screen-space VFX:** `WindowMonsterFX`, `ChaseMonsterFX`, `DoorMonsterHUD`, `HorrorAtmosphereOverlay` (VHS snow/scanlines/vignette), `LightningFlashGui`, `ReviveCinematicGui`.
4. **3D world-space monitors:** `DeliveryVan.CabInterior.TrackerScreen` GPS radar, `CamMonitor`, and `BrokenBorder_*` glass rim cracks.

## 5. Non-Destructive Runtime HUD Polish & Inertia (`v760` / `v794`)
- **`HUDInertiaController` (`v760`):** Applies 2nd-order spring-damper turn inertia, walk/sprint bobbing, forward/back depth parallax, and van micro-rumble to whitelisted `PixelGame_*` panels while leaving `DeathScreenGui`, vignettes, crosshair, and interactive modals untouched.
- **`HUDPolishController` + `ReplicatedStorage.Shared.HUDThemeConfig` (`v794` / `v797`):** Non-destructive runtime CRT polish layer (Roblox Topbar safe-zone alignment at `Y >= 58px` for `[M] WRIST PDA` + `[N] CURSOR` + `QuotaStatusBar`, analog-CRT hardware bezels/rivets/status LEDs, `Graphic_ECGHeartbeat` health frame cohesion, tactile Hotbar focus brackets & 5-cell battery ticks, `PixelGame_HUDAtmosphere` vignette, monster `EM NOISE` flickers, bottom-left `KeybindMicroDock`, weathered `StartNextShiftBtn` Dispatch Ignition Switch `HUDPolish_IgnitionSkin`, and `~1.8s` typewriter `PhaseStampBanner` on Manor entry / Curse Surge / Shift / Quota) with **zero destructive edits** to `StarterGui`, `HealthBarController`, or `DeathScreenGui`. Toggle/revert instantaneously via `HUDThemeConfig.Enabled = false` (or per-feature in `HUDThemeConfig.Features`) or `LocalPlayer:SetAttribute("HUDPolishEnabled", false)`.
- **`LeaderboardController` (`v795` / `v797`):** Replaces Roblox's default `PlayerList` with `PlayerGui.PixelGame_Leaderboard` (custom analog-CRT Crew Roster showing avatar headshot, micro-HP bar, live status chips `KIA`/`MANOR`/`SURGE!`/`CURSED`/`DRV`/`VAN`/`CARGO`/`CORPSE`/`ACTIVE`, `Cash`/`Deliveries`/`Shifts`, `[Tab]` collapse/expand, automatic `ToastList` clearance, plus `CrewRosterSynergy`: KIA `Graphic_FlatlineECG` sweep + radio static cut, `[C]` Walkie `TX` portrait equalizer, and urgent Curse Surge strobe). Toggle/revert cleanly via `HUDThemeConfig.Features.CustomLeaderboard = false` (or `CrewRosterSynergy = false`) or `LocalPlayer:SetAttribute("CustomLeaderboardEnabled", false)`.
- **`CustomCursorController` (`v798`):** Replaces the default OS cursor with `PlayerGui.PixelGame_CustomCursor` (16-bit stepped CRT arrow with amber bevel, phosphor-green `[ ]` hover brackets over clickable `GuiButton`s, click ripple, subtle 3-dot phosphor trail, and minimal `3×3` First-Person `CenterReticle` that yields to `CombatHUD` crosshairs & Roblox's ESC menu). Revert cleanly via `HUDThemeConfig.Features.CustomCursor = false` or `LocalPlayer:SetAttribute("CustomCursorEnabled", false)`.
