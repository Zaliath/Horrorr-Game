# UI Placeholders & Deferred Pixel Overhaul Tracker

This document tracks every UI screen, icon, widget, or procedural control that is currently **deferred**, **using a temporary `AssetCatalog` placeholder**, or **awaiting dedicated pixel art** so the next UI overhaul pass knows exactly what needs custom artwork or wiring.

> **Source Catalog:** `ReplicatedStorage.Assets.PixelUI.AssetCatalog` (59 total image keys: 43 shared Lobby base assets + 16 Group-owned `382676491` Main-Game additions) and [`Assets/UI/PixelCRT/manifest.json`](Assets/UI/PixelCRT/manifest.json).  
> **Rule Reminder:** Whenever you add a placeholder UI element or replace one with final pixel art, update this file (see [`GEMINI.md`](GEMINI.md), [`CLAUDE.md`](CLAUDE.md), and [`README.md`](README.md)).

---

## 1. Deferred Place Wiring (Pixel Templates Ready, Controllers Pending)

*None — all `StarterGui.PixelLobby_*` (`TopBar`, `Garage`, `Items`, `Emotes`, `Dossier`, `DailyLogin`, `BayHUD`, `Settlement`, `Notification`, and `PixelLobby_Settings`) in `THE horror driving game` (`placeId: 124598324996118`) and all `StarterGui.PixelGame_*` templates in `The game part` (`placeId: 93445054108906`) are wired to live client controllers and `ReplicatedStorage.Shared.UITheme`.*

---

## 1b. Missing Custom Pixel Art Using Temporary Catalog Fallbacks (`THE horror driving game`, `placeId: 124598324996118`)

| UI Element | Studio Hierarchy / Path | Controller / Owner | Temporary Fallback Used | Needed Custom Art for Next UI Pass |
| --- | --- | --- | --- | --- |
| Daily Login Nav & Modal Header Icon | `StarterGui.PixelLobby_TopBar.TopBarFrame.NavButtons.DailyBtn.Icon` & `StarterGui.PixelLobby_DailyLogin.ModalRoot.HeaderBar.HeaderIcon` | `DailyLoginController` / `HubLobbyController` | Uses `AssetCatalog.Images.Icon_Clock` | Dedicated 16×16 pixel calendar / timecard punch icon (`Icon_Calendar`) |

---

## 2. Missing Custom Pixel Art Using Temporary Catalog Fallbacks (`The game part`, `placeId: 93445054108906`)

| UI Element | Studio Hierarchy / Path | Controller / Owner | Temporary Fallback Used | Needed Custom Art for Next UI Pass |
| --- | --- | --- | --- | --- |
| 12 Monster Bestiary Portraits | `StarterGui.PixelGame_WristPDA.BottomRightDock.Body.Page_Guide.GuideList.EntryTemplate.PortraitFrame.Icon` (and Lobby `PixelLobby_Dossier`) | `WristMenuController` | Shares `Icon_MonsterUnknown`, `Icon_Skull`, and `Tile_DitherStatic` | 12 unique 32×32 dithered pixel monster portraits (one per monster) |
| Run Card Draft Modal Card Icons | `StarterGui.PixelGame_CardDraft.Backdrop.ModalRoot.CardsRow.Card_1..3.IconImg` | `CardUpgradeController` | Reuses existing `AssetCatalog.Images` (`Icon_Bolt`, `Icon_Flare`, `Icon_Medkit`, `Icon_Eye`, `Icon_Engine`, `Icon_Flashlight`, `Icon_Wrench`, `Icon_Clock`, `Icon_Credits`, `Icon_Skull`, `Icon_Warning`) | Dedicated 16×16 / 24×24 Run Card pixel emblem set |
| Secondary Monster Threat HUDs | Runtime `PlayerGui.ForestHunterHUD`, `StareMonsterHUD`, `PorchMonsterHUD`, `HitchhikerHUD` | `ForestHunterController`, `StareMonsterController`, `PorchMonsterController`, `HitchhikerController` | Separate runtime `ScreenGui`s instead of unified `PixelGame_MonsterAlerts` banners | Consolidate remaining secondary monster prompts/alerts into `StarterGui.PixelGame_MonsterAlerts` |

---

## 3. Procedural / Non-Pixel UI Elements Temporarily Retained (`The game part`)

| UI Element | Studio Hierarchy / Path | Controller / Owner | Current Implementation | Planned Pixel Replacement |
| --- | --- | --- | --- | --- |
| Wrist PDA Admin Console Controls | `StarterGui.PixelGame_WristPDA.BottomRightDock.Body.Page_Admin` (`AdminCommandScroll`, `AdminDropdownOverlay`, `AdminViewSwitchBtn`, `Persp_1..3`) | `WristMenuController` | Clears `CmdRow_Template` and generates procedural `UITheme.WireButton` dev/admin cards dynamically | Migrate admin command cards and dropdown rows to pixel templates (using `CmdRow_Template` / `OptionTemplate` image styling) |
| Custom Proximity Prompts | Runtime `BillboardGui`s managed by `PromptUIController` | `PromptUIController` | Circular modern keybadge + dual-arc hold ring + rounded pill action text | Replace with 16-bit square pixel keycap frame + segmented pip hold bar matching `PixelGame_MonsterAlerts.BottomAlertStack` |
| Hotbar Mini-Bar Fills | `StarterGui.PixelGame_Hotbar.HotbarRoot.Slots.Slot_1..3.FillTrack.Fill` | `HotbarController` | Flat `Frame` fill bar inside pixel card | Replace with micro segmented pixel pips (`Pip_*`) or pixel-bordered progress slice |
| Survival Health & Status Icons | Runtime `PlayerGui.PixelGame_Health` (`HealthRoot`) | `HealthBarController` | Procedural 16×16 `EditableImage` pixel icons (`Weight`, `Hunger`, `Thirst`, `Cold`, `Injury`, `Fear`, `Other`, `Shield`, `Boot`) & diagonal hatch tile | Optional custom `AssetCatalog` icon uploads if desired |
| Flip Van Cooldown Overlay | `StarterGui.PixelGame_Speedometer.FlipVanContainer.FlipVanBtn.CooldownFill` | `VanController` | Flat semi-transparent cooldown overlay `Frame` | Replace with pixel dither cooldown sweep / pip countdown indicator |
| Parcel Damage Crack Overlays | `StarterGui.PixelGame_ShiftHUD.PackageConditionHUD.WireframeParcel.Crack1` & `Crack2` | `ShiftController` | Rotated flat `Frame` diagonal lines | Swap in dedicated pixel crack overlays over `Icon_ParcelWireframe` |
| Remote Van Feed Mini Boost Fill | `StarterGui.PixelGame_WristPDA...LiveVanFeedContainer.MiniTelemetryBox.MiniBoostTrack.MiniBoostFill` | `WristMenuController` | Flat `Frame` fill bar inside `MiniBoostTrack` | Replace with micro segmented `Pip_*` row |

---

## 4. Intentionally Procedural / Diegetic / Reverted Elements (Keep As-Is)

These layers are fullscreen optical/camera VFX, 3D world-space diegetic monitors, or smooth calibrated / procedural terminal layers intentionally kept or reverted per user design and should **not** be replaced with 2D pixel frame or pip templates:
- **Reverted P.A.R.A.L.L.A.X. Procedural CRT Terminal Death Screen (`DeathScreenController` -> `PlayerGui.DeathScreenGui`):**
  - Intentionally reverted from `StarterGui.PixelGame_DeathScreen` (removed from `StarterGui`) back to the procedural CRT `DeathScreenGui` (`Phase0Intro` oscilloscope flatline, `Phase1Terminal` PowerShell typewriter, 4-quadrant `Phase2Overview` with responsive `Scale` layout + `UITextSizeConstraint`, and `SpectatorOverlay`).
- **Reverted Smooth Calibrated Gauge & Progress Bars (Keep Pre-Overhaul Style):**
  - `StarterGui.PixelGame_Stamina.StaminaBarContainer.BarTrack` (`StaminaFill`, `DrainGhost`, `SliderThumb`, `RecoveryTick` — `SprintController`)
  - `StarterGui.PixelGame_Speedometer.SpeedoPanel.BoostRow.BoostTrack` (`BoostFill`, `BoostThumb`) & `FuelRow.FuelTrack` (`FuelFill` — `VanController`)
  - `StarterGui.PixelGame_WristPDA.BottomRightDock.Body.Page_Status.ECGCard.HpTrack` (`HpFill` — `WristMenuController`)
  - `StarterGui.PixelGame_MonsterAlerts.TopAlertStack.ChaseBanner.MeterBg` (`Fill` — `ChaseMonsterController`)
  - `StarterGui.PixelGame_MonsterAlerts.BottomAlertStack.DoorMashHUD.MashBarFrame` (`MashFill` — `DoorMonsterController`)
- **Fullscreen screen-space vignettes, flashes, and cinematics:** `WindowMonsterFX`, `ChaseMonsterFX` (`RearVignette`, `RamFlash`, `SwallowBlackout`), `DoorMonsterHUD` (`EdgeVignette`, `RipFlash`), `HorrorAtmosphereOverlay`, `LightningFlashGui`, and `ReviveCinematicGui`.
- **3D world-space `SurfaceGui`s:** `DeliveryVan.CabInterior.TrackerScreen` (`ShiftController` GPS radar) and `BrokenBorder_*` (`WindowMonsterController` shattered glass rim cracks).
