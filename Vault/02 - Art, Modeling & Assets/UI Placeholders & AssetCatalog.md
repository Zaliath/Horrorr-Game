---
type: art
status: partial
place: both
tags:
  - type/art
  - status/partial
  - place/both
  - system/ui
updated: 2026-12-04
---

# UI Placeholders & AssetCatalog Tracker

Back to [[00 - Dashboard]] · Mirror of `Horrorr-Game/UI_PLACEHOLDERS.md` · Related: [[UI & Template Rules]] · [[Active Backlog & Roadmap]]

---

## 1. Source Pixel Art Kit (`ReplicatedStorage.Assets.PixelUI.AssetCatalog`)
**59 total image keys** (`Assets/UI/PixelCRT/manifest.json` + 18 Studio UI `Prefabs`):
- **43 Shared Lobby Base Assets:** 11 9-slice panel/button/badge frames, 6 tileable CRT/dither/hazard textures, 4 gauge pips, 1 pixel divider, 21 16×16 icons (`_PreviewSheet.png`).
- **16 Group-Owned (`382676491`) Main-Game Additions:** `Tile_DitherHeader_Crimson`, `Graphic_VanWireframe` (64×96), `Graphic_FlatlineECG` (96×32), `Graphic_ECGHeartbeat` (96×32), `Graphic_DeathSkullBanner` (48×48), `Icon_ParcelWireframe` (32×32), plus 10 16×16 icons (`Icon_Clock`, `Icon_Wrench`, `Icon_Engine`, `Icon_FlipVan`, `Icon_PDA`, `Icon_Radio`, `Icon_Cassette`, `Icon_Walkie`, `Icon_Eye`, `Icon_Settings`).

All 10 Lobby templates (`BayHUD`, `DailyLogin`, `Dossier`, `Emotes`, `Garage`, `Items`, `Notification`, `Settlement`, `Settings`, `TopBar`) and all 13 Main-Game `PixelGame_*` templates are wired to live controllers. In Main Game (`v760` / `v794`), `HUDInertiaController` and `HUDPolishController` (`HUDThemeConfig`) add a reversible non-destructive runtime CRT bezel/ECG/topbar/parallax polish layer on top of `StarterGui` without modifying underlying templates (live revert via `HUDPolishEnabled = false`).

---

## 2. Open Custom Pixel Art Backlog *(Fallbacks Currently Used)*
| Place | UI Element | Studio Path | Owner Controller | Current Fallback | Needed Art |
| --- | --- | --- | --- | --- | --- |
| Lobby | Daily Login Nav & Header Icon | `StarterGui.TopBar...DailyBtn.Icon` & `DailyLogin...HeaderIcon` | `DailyLoginController` / `HubLobbyController` | `Icon_Clock` | 16×16 pixel calendar / timecard punch (`Icon_Calendar`) |
| Both | 12+ Monster Bestiary Portraits | `PixelGame_WristPDA...Page_Guide...PortraitFrame.Icon` & Lobby `Dossier` | `WristMenuController` | `Icon_MonsterUnknown`, `Icon_Skull`, `Tile_DitherStatic` | Unique 32×32 dithered pixel portrait per monster |
| Main | Secondary Monster Threat HUDs | Runtime `ForestHunterHUD`, `StareMonsterHUD`, `PorchMonsterHUD`, `HitchhikerHUD` | Secondary monster controllers | Separate runtime `ScreenGui`s | Consolidate into `StarterGui.PixelGame_MonsterAlerts` |

---

## 3. Procedural Elements Awaiting Pixel Upgrade (`The game part`)
| UI Element | Studio Path | Owner | Current | Planned Replacement |
| --- | --- | --- | --- | --- |
| Wrist PDA Admin Console Controls | `PixelGame_WristPDA...Page_Admin` | `WristMenuController` | Procedural `UITheme.WireButton` rows | Pixel `CmdRow_Template` / `OptionTemplate` styling |
| Main-Game Proximity Prompts | Runtime `BillboardGui`s | `PromptUIController` | Circular keybadge + dual-arc ring | 16-bit square pixel keycap + pip hold bar (matching Lobby) |
| Hotbar Mini-Bar Fills | `PixelGame_Hotbar...Slot_1..3.FillTrack.Fill` | `HotbarController` | Flat `Frame` fill bar | Micro segmented `Pip_*` or pixel-bordered slice |
| Survival Health & Status Icons | Runtime `PixelGame_Health.HealthRoot` | `HealthBarController` | Procedural 16×16 `EditableImage` icons & hatch tile | Optional `AssetCatalog` uploads |
| Flip Van Cooldown Overlay | `PixelGame_Speedometer...FlipVanBtn.CooldownFill` | `VanController` | Flat semi-transparent `Frame` | Pixel dither sweep / pip countdown |
| Parcel Damage Cracks | `PixelGame_ShiftHUD...WireframeParcel.Crack1/2` | `ShiftController` | Rotated diagonal `Frame` lines | Dedicated pixel crack overlays over `Icon_ParcelWireframe` |
| Remote Van Mini Boost Fill | `PixelGame_WristPDA...MiniBoostTrack.MiniBoostFill` | `WristMenuController` | Flat `Frame` fill | Micro segmented `Pip_*` row |

> **Remember:** Never overwrite the protected procedural/smooth elements listed in [[UI & Template Rules#4. Protected Procedural / Reverted UIs (DO NOT Pixel-Overwrite!)]].
