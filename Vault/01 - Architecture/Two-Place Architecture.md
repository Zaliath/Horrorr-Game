---
type: architecture
status: live
place: both
tags:
  - type/architecture
  - status/live
  - place/both
updated: 2026-12-04
---

# Two-Place Architecture

Back to [[00 - Dashboard]] · Related: [[Tags, Attributes & Remotes]] · [[Settings & Persistence]] · [[Camera & RenderPriority Stack]]

Both places belong to **Universe `10777912870`** and share the `--!strict` modular `ReplicatedStorage.Shared.Loader` architecture (`Init()` → `Start()`, services registered in `ServiceList`, controllers registered in `ControllerList`).

---

## 1. Main Game — `The game part` (`placeId: 93445054108906`)

### Server Services (`ServerScriptService.Server.Services` — 29 Live)
| Domain | Services |
| --- | --- |
| **Core Framework** | `DataService`, `ReplicationService`, `AntiExploitService`, `MonetizationService` |
| **Core Loop & Map** | `MapService`, `ShiftService`, `PackageService`, `ChuteService`, `SalvageService`, `ContrabandService`, `TrafficService` |
| **Van & Modular Build** | `VanDamageService`, `VanBuildService`, `UpgradeService`, `TetherGrabService` |
| **Shops & Economy** | `ShopService`, `ChuteShopService`, `BioSalvageService`, `TaxService` |
| **Player, Combat & PDA** | `CombatService`, `OilFireService`, `FlashlightService`, `SprintService`, `StatusEffectService`, `EmoteService`, `WristService`, `DeathService` |
| **Threats & Modifiers** | `MonsterService`, `ContractService` |

### Server Modules (`ServerStorage.Modules`)
- `ProceduralRoadGraph` — Seeded loop-based road graph generator (6 macro formations, zero dead ends).
- `ChunkBuilder` — Pooled HorrorKit road/house/forest/landmark/prop chunk builder (`GROUND_TOP_Y = 0.86`, `ROAD_BOTTOM_Y = 0.26`, `ROAD_DECK_Y = 1.11`).
- `Monsters/` *(16 active AI modules)*: `CargoMonster`, `ChaseMonster`, `CreepyCrawlieMonster`, `DoorMonster`, `FogMonster`, `ForestHunter`, `GremlinMonster`, `HitchhikerMonster`, `KarnaboMonster`, `PhantomSemiMonster`, `PorchMonster`, `ProgenitorMonster`, `SpireStalkerMonster`, `StareMonster`, `WindowMonster`, `WulverMonster`.

### Client Controllers (`StarterPlayerScripts.Client.Controllers` — 61 Live)
| Domain | Controllers |
| --- | --- |
| **Core & Preload** | `NetController`, `AssetPreloadController`, `CmdrController`, `NotificationController`, `PromptUIController`, `VFXController`, `LeaderboardController` |
| **Camera, Audio & World** | `CameraController`, `AtmosphereCameraController`, `AudioController`, `RainController`, `ForestAtmosphereController`, `WildlifeAmbianceController`, `PurgeFireController` |
| **Delivery Van** | `VanController`, `VanAnimController`, `VanAudioController`, `VanBuildController`, `VanCamController`, `VanImmersionController`, `DashController` |
| **Core Loop & Shops** | `ShiftController`, `SalvageChestController`, `ContrabandController`, `UpgradeShopController`, `PersonalUpgradeController`, `ChuteShopController`, `CombatShopController`, `BioSalvageController`, `ContractController`, `FactoryMascotController` |
| **Player, Gear & UI** | `WristMenuController`, `HotbarController`, `HealthBarController`, `HUDInertiaController`, `HUDPolishController`, `SprintController`, `FlashlightController`, `CarryAnimController`, `BagAnimController`, `TetherGrabController`, `CombatController`, `OilFireController`, `EmoteController`, `DeathScreenController` |
| **Monsters (16)** | `CargoMonsterController`, `ChaseMonsterController`, `CreepyCrawlieController`, `DoorMonsterController`, `FogMonsterController`, `ForestHunterController`, `GremlinMonsterController`, `HitchhikerController`, `KarnaboController`, `PhantomSemiController`, `PorchMonsterController`, `ProgenitorController`, `SpireStalkerController`, `StareMonsterController`, `WindowMonsterController`, `WulverController` |

### Shared Modules (`ReplicatedStorage.Shared` — 25 Live)
`BestiaryDefs`, `BioSalvageDefs`, `ChuteShopDefs`, `CombatVFX`, `Config`, `ContrabandDefs`, `ContractDefs`, `CosmeticDefs`, `EmoteChoreography`, `Enums`, `FlashlightDefs`, `HUDThemeConfig`, `Loader`, `LobbyEmoteDefs`, `NetDefs`, `Spring`, `StatusEffectDefs`, `TaxConfig`, `Types`, `UITheme`, `Util`, `VanBuildDefs`, `VanDamage`, `VanUpgrades`, `WeaponDefs`.

### `StarterGui` Templates (14 UI + `Cmdr`)
`PixelGame_Armory`, `PixelGame_BioSalvage`, `PixelGame_CombatHUD`, `PixelGame_Hotbar`, `PixelGame_MonsterAlerts`, `PixelGame_Notification`, `PixelGame_PersonalUpgrades`, `PixelGame_ShiftHUD`, `PixelGame_Speedometer`, `PixelGame_Stamina`, `PixelGame_VanImmersion`, `PixelGame_VanUpgrades`, `PixelGame_WristPDA`, `Realism Mod` *(plus `Cmdr`, and runtime `DeathScreenGui`, `PixelGame_Health`, `PixelGame_ContrabandHUD`, `PixelGame_HUDAtmosphere`, `PixelGame_Leaderboard`)*.

---

## 2. Walkable Hub / Lobby — `Graveyard Express` (`placeId: 124598324996118`)
**Parking-Lot Depot Map (`Workspace.LobbyMap`, Lot 04):** Storefront strip (Van Skins & Garage, Pre-Game Supply Cage, Crew Emotes Lounge), Espresso Machine (`+25s` speed), Weekly Attendance Login Board, Master Night-Shift Dispatch Board, Leaderboard, Field Guide Dossier, and 6-Stall Departure Van Row (Bays 01–03 active walk-in matchmaking + 5s launch into Main Game).

### Server Services (8 Live)
`AntiExploitService`, `CurrencyService`, `DailyLoginService`, `DataService`, `HubLobbyService`, `MonetizationService`, `PartyService`, `ReplicationService`.

### Client Controllers (18 Live)
`AssetPreloadController`, `AudioController`, `CameraController`, `CmdrController`, `CurrencyController`, `DailyLoginController`, `HubLobbyController`, `LobbyAtmosphereController`, `LobbyMascotController`, `LobbyPlayerController`, `LobbyPromptController`, `MainMenuController`, `MatchmakingController`, `MenuFXController`, `NetController`, `NotificationController`, `SettingsController`, `VFXController`.

### Shared Modules (14 Live)
`BestiaryDefs`, `CodeDefs`, `Config`, `CosmeticDefs`, `DailyLoginDefs`, `EmoteChoreography`, `Enums`, `Loader`, `LobbyEmoteDefs`, `LobbySupplyDefs`, `NetDefs`, `Types`, `UITheme`, `Util`.

### `StarterGui` Templates (10 Live)
`BayHUD`, `DailyLogin`, `Dossier`, `Emotes`, `Garage`, `Items`, `Notification`, `Settlement`, `Settings`, `TopBar`.
