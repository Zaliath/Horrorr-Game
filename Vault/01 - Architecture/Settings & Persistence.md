---
type: architecture
status: live
place: both
tags:
  - type/architecture
  - status/live
  - place/both
  - system/data
updated: 2026-12-02
---

# Settings & Persistence (`ProfileStore`)

Back to [[00 - Dashboard]] · Related: [[Two-Place Architecture]] · [[Economy, Tax & Progression]] · [[Roblox Studio & MCP Quirks]]

---

## 1. Account Profile Store (`Clockwork_Acc_v1`, `SchemaVersion = 2`)
Managed by `DataService` in **both** Lobby (`124598324996118`) and Main Game (`93445054108906`).
- **API Rule:** Always use `DataService:GetAccountData(player)` and `DataService.OnAccountLoaded` — never `GetProfile` or `OnSlotLoaded`.
- **Cross-Place Safety:** Always call `DataService:FlushPlayer(player)` (`accProf:Save()`) before `TeleportService:TeleportAsync`.

### Persisted Account Data Fields
| Field | Default | Purpose |
| --- | --- | --- |
| `LobbyCurrency` (`Credits`) | `150` *(new accounts)* | Unified cross-place currency across Lobby & Main Game. |
| `StoredRevives` | `3` | Persistent revives (unlimited free for `IsDeveloper == true`; Cmdr `addrevives`). |
| `LastSettlement` | `nil` | Most recent itemized SA-98 Corporate Tax & Property Damage audit receipt displayed on Lobby return. |
| `BestiaryUnlocked` | `{}` | Unlocked entries across the 12+ Monster Field Guide (`BestiaryDefs`). |
| `OwnedCosmetics` / `EquippedCosmetics` | Defaults | `VanPaint`, `Horn`, `Bobblehead` cosmetics (`CosmeticDefs`). |
| `OwnedEmotes` / `EmoteWheel` | Defaults | Lobby & Main Game 3D co-op emotes (`LobbyEmoteDefs`, plus admin-granted `Whatever`). |
| `SupplyStock` | `{}` | Up to 3 stock per pre-game supply item (`LobbySupplyDefs`). |
| `DailyLogin` | Cycle day 1 | Repeating 7-day weekly attendance state (`DailyLoginDefs`, UTC rollover). |
| `RedeemedCodes` | `{}` | Idempotent promo code tracking (`CodeDefs`, `DataService:RedeemCode`). |
| `ProcessedReceipts` | `{}` | Idempotent `MarketplaceService.ProcessReceipt` ledger (`MonetizationService`). |
| `OwnedGamePasses` | `{}` | Cached/verified pass ownership (`TacticalFlashlight`, `CourierBoots`, `HazardSuit`). |
| `Settings` | See table below | Persisted player preferences synced to `LocalPlayer` attributes on join. |

---

## 2. Live Player Settings (Wrist PDA `[M]` → Settings & Lobby `Settings`)
| Setting Key | `LocalPlayer` Attribute | Values & Default | Live Listeners |
| --- | --- | --- | --- |
| `FOV` | `SettingFOV` | `70`–`100` (default `70`) | `AtmosphereCameraController`, `VanController` |
| `ViewBobbing` | `SettingViewBobbing` | `true` / `false` (default `true`) | `AtmosphereCameraController` |
| `CameraShake` | `SettingCameraShake` | `true` / `false` (default `true`) | `AtmosphereCameraController`, `VanController`, Monster Controllers |
| `VanStartThirdPerson` | `SettingVanStartThirdPerson` | `true` / `false` (default `false`) | `VanController` |
| `MasterVolume` | `SettingMasterVolume` | `0.0`–`1.0` | `AudioController`, `VanAudioController`, `RainController` |
| `RainQuality` | `SettingRainQuality` | Quality tier | `RainController` |
| **`ForestQuality`** | **`SettingForestQuality`** | `"Low" \| "Medium" \| "High" \| "Ultra"` (**default `"High"`**) | `ForestAtmosphereController` (applies live with zero rejoin!) |

---

## 3. Cross-Place `TeleportData` Payload (Lobby → Main Game)
Packed by `PartyService:LaunchCrew` (`TeleportService:TeleportAsync` with `ReservedServerId`):
- `Difficulty` — `"STANDARD"` or `"HARDCORE"` (toggled by Host in `BayHUD`).
- `CrewLoadouts` — Up to 3 staged pre-game supply items per player (`TacticalMedkit`, `SpareJerrycan`, `RoadFlares`, `HighLumenBattery`, `StaminaShot`).
- `BroughtInPersonalCash` — Credits brought from Lobby (`0%` tax on return; newly earned cash is taxed per `TaxConfig`).
- `EquippedVanCosmetics` — Host's `VanPaint`, `Horn`, and `Bobblehead` applied to `DeliveryVan`.
