---
type: architecture
status: live
place: both
tags:
  - type/architecture
  - status/live
  - place/both
  - system/networking
updated: 2026-12-04
---

# Tags, Attributes & Remotes Registry

Back to [[00 - Dashboard]] · Related: [[Two-Place Architecture]] · [[Settings & Persistence]] · [[Roblox Studio & MCP Quirks]]

> Check this registry BEFORE creating any new `RemoteEvent`, `CollectionService` tag, or Attribute so systems never duplicate or collide.

---

## 1. `CollisionGroup`s
- `Default` — World geometry, solid trees/props, players (when not transitioning seats).
- `VanBody` — Delivery Van chassis & shell (does not collide with `VanWheel`).
- `VanWheel` — Van tires (do not collide with `VanBody` or each other).
- `CargoBox` — Unanchored `DeliveryBox` parcels (excluded from chase-cam occlusion).
- `VanSeat` — Non-collidable seat transition helper group.

---

## 2. `CollectionService` Tags
| Tag | Applied To | Used By |
| --- | --- | --- |
| `DeliveryBox` / `EmergencyBox` | Physics cargo parcels in `workspace` | `PackageService`, `ChuteService`, `ShiftService`, `TetherGrab`, `CargoMonster`, `VanDrive`, `VanController` (cam exclude) |
| `ShopPrompt` | `ProximityPrompt`s with `ShopId` attribute (`VanUpgrades`, `PersonalUpgrades`, `Weapons`, `Stamina`, `Gear`) | `ShopService`, `PromptUIController` |
| `SpawnedHorrorHouse` | Procedural delivery & decorative houses | `ChunkBuilder`, `ForestAtmosphereController` (foliage clearance) |
| `SpawnedHauntedManor` | Walk-inside 2-story Haunted Manors (`Manor_A_GrandFoyer`, `Manor_B_HearthLodge`) | `ChunkBuilder`, `MapService`, `ContrabandService`, `ContrabandController`, `PorchMonster` (skip) |
| `ContrabandItem` / `ContrabandModel` | Cursed Contraband roots & models in `Workspace.ContrabandItems` | `ContrabandService`, `TetherGrabService`, `TetherGrabController`, `VanDrive`, `VanController` (cam exclude) |
| `ForestCustomTree` | Ring 1–3 custom horror tree models (`Tree_*`) | `ChunkBuilder`, `ForestAtmosphereController` (canopy wind sway & Low hide) |
| `ForestStoryProp` | Custom floor storytelling props (`Prop_*`) | `ChunkBuilder`, `ForestAtmosphereController` (Low hide) |
| `ForestBerm` | Gentle 1–3 stud roadside dirt mounds | `ChunkBuilder`, `ForestAtmosphereController` (Low hide) |
| `ForestRoadPuddle` | Wet glossy roadside puddles | `ChunkBuilder`, `ForestAtmosphereController` (Ultra storm ripples) |
| `ForestBackdropRidge` | Non-colliding endless dark pine-ridge wall | `ChunkBuilder` |
| `SalvageChest` | Roadside distress-flare loot crates | `ChunkBuilder`, `SalvageService`, `SalvageChestController` |
| `PoliceStrobeRed` / `PoliceStrobeBlue` | `Landmark_PoliceRoadblock` emergency beacons | `ChunkBuilder`, client strobe FX |
| `ActiveSpireStalker` | Active [[SpireStalker]] world model | `SpireStalkerMonster`, `ForestAtmosphereController` (branch sway & leaf burst), `AudioController` (cricket silence cut) |

---

## 3. Key Replicated Attributes
### `LocalPlayer` / `Player` Attributes
- **Settings (persisted in `Clockwork_Acc_v1`):** `SettingFOV`, `SettingViewBobbing`, `SettingCameraShake`, `SettingVanStartThirdPerson`, `SettingMasterVolume`, `SettingRainQuality`, **`SettingForestQuality`** (`"Low" | "Medium" | "High" | "Ultra"`), `SettingFisheye` *(optional toggle, defaults enabled)*.
- **Gameplay State:** `CarryingPackage`, `CarryingShopItem`, `CarryingContraband`, `CarriedContrabandUid/Id/Name/Weight/Value`, `TetherContrabandWeight`, `InManorZone`, `ManorCurseSurgeProx`, `ManorCurseSurgeUrgency`, `FreeCursorUnlocked`, `HUDPolishEnabled`, `CustomLeaderboardEnabled`, `BackpackTier`, `HasFieldBackpack`, `BagSlot1`–`BagSlot3`, `BagTrayOpen`, `BagPullSeq`/`BagPullKind`/`BagPullItemId`, `BioPouchCount`, `BioPouchMax`, `WeaponSlot1Id`–`WeaponSlot3Id`, `FlashlightTier`, `FlashlightOn`, `FlashlightBattery`, `FlashlightMaxBattery`, `FlashlightCharging`, `FlashlightSpareBatteries`, `UnlockedShoulderClip`, `FlashlightShoulderClip`, `FlashlightAimPitch`, `OilFuel`, `HasLighter`, `IsSprinting`, `IsExhausted`, `Stamina`, `MaxStamina`, `BaseMaxHealth`, `EffectiveMaxHealth`, `StatusSpeedMult`, `StatusWeight`, `StatusHunger`, `StatusThirst`, `TetherItemVolume`, `TetherItemId`, `CombatIsAiming`, `CombatCamRecoilPitch/Yaw/Roll/Z`, `CombatAdsFovDelta`, `WristMenuOpen`, `VanSwitchActive`, `DoorRipDragging`, `RemoteVanCamMode`, `ForestHunterKnockback`, `IsDeveloper`, `AdminWalkSpeed`, `AdminFly`, `AssetsPreloaded`.

### `Workspace.DeliveryVan` Attributes
- **Core / Doors:** `Scale`, `DriveSign`, `SteerSign`, `MaxCargoBoxes`, `CargoBoxes`, `ContrabandWeightPenalty`, `VanFuel`, `VanHealth`, `VanBoostFov`, `VanCoastUntil`, `VanStunned`, `VanSwallowed`, `HeadlightsOn`, `RemoteDriverUserId`, `FrontDoorOpenL/R`, `SlideDoorOpen`, `RearDoorsOpen`, `WindowCoverL/R`, `WindowBrokenL/R`, `WindowRollL/R`, `WindowRollTargetL/R`.
- **Damage Zones:** `DmgFront`, `DmgBody`, `DmgHeadlights`, `DmgWindshield`, `DmgWindowL`, `DmgWindowR`.
- **Threat States:** `ChaseActive`, `ChaseDistance`, `ChaseState`, `WindowApproachSide`, `WindowThreatSide`, `WindowThreatEvent`, `WindowThreatEventSeq`, `WindowThreatEventTime`, `DoorThreatActive`, `DoorThreatState`, `DoorThreatOpenGrace`, `GremlinCrawlProgress`, `CargoCounterTelegraph`, `CargoCounterSeq`, `CargoKickReady`, `PhantomSemiActive`.

### `Workspace` Global Attributes
- `ActiveForestQuality`, `ForestWindStrength`, `RainIntensity`, `SpireStalkerState`, `WulverActive`, `WulverSanctuaryPos`, `ShiftPhase`, `HauntedManorCount`, `CorporateAuditActive`, `CorporateAuditRemaining`.

---

## 4. `ReplicatedStorage.Shared.NetDefs` Remotes

### Main Game (`The game part`)
| Category | Remotes (`C2S` / `S2C` / `Both`) |
| --- | --- |
| **Core & Handshake** | `ClientReady` (C2S), `PingSample` (RF C2S), `Notification` (S2C) |
| **Shift, Map & Payday** | `ShiftState` (S2C), `ShiftAction` (C2S), `DeliveryFX` (S2C), `ShiftPaystub` (S2C), `DispatchPA` (S2C), `BestiaryUnlock` (S2C), `TeamPing` (C2S), `TeamPingFX` (S2C) |
| **Van & Upgrades** | `UpgradeAction` (C2S), `UpgradeState` (S2C), `VanImpact` (C2S), `VanDamageFX` (S2C), `VanCamSwitch` (C2S), `VanBuildAction` (RF C2S), `VanBuildState` (S2C), `VanBuildFX` (S2C), `MinigunFire` (C2S) *(plus van-embedded `DeliveryVan.VanControl`)* |
| **Player, PDA & Tether** | `FlashlightToggle` (C2S), `FlashlightAim` (C2S), `SprintInput` (C2S), `StatusEffectsState` (S2C), `WristAction` (C2S), `WristState` (S2C), `WalkieCallout` (C2S), `WalkieCalloutFX` (S2C), `PlayerAction` (C2S), `PlayerActionFX` (S2C), `PerformEmote` (Both), `EmoteFreezeLock` (C2S), `SetEmoteWheelSlot` (C2S), `TetherAction` (RF C2S), `TetherAim` (C2S), `TetherFX` (S2C) |
| **Combat, Salvage & Shops** | `CombatAction` (C2S), `CombatFX` (S2C), `CombatState` (S2C), `CombatShopAction` (RF C2S), `OilFireAction` (C2S), `OilFireFX` (S2C), `BioSalvageAction` (RF C2S), `BioSalvageDrop` (C2S), `BioSalvageFX` (S2C), `BioSalvageState` (S2C), `ChuteShopAction` (C2S), `ChuteShopFX` (S2C), `SalvageAction` (C2S), `SalvageState` (S2C), `ContrabandAction` (C2S), `ContrabandFX` (S2C), `ContrabandState` (S2C) *(plus legacy `OpenShop`)* |
| **Contracts & Death** | `ContractAction` (RF C2S), `ContractState` (S2C), `ContractFX` (S2C), `DeathReport` (S2C), `ReviveRequest` (C2S) |
| **Monsters** | `WindowCover` (C2S), `WindowHit` (C2S), `DoorMash` (C2S), `ForestHunterSpotted` (C2S), `StareGaze` (C2S), `CargoDefend` (C2S), `PorchFlash` (C2S), `HitchhikerInteract` (C2S), `FogFlash` (C2S), `CrawlieStomp` (C2S), `CrawlieMash` (C2S), `CrawlieFX` (S2C), `SpireLightProvoke` (C2S), `SpireStruggleMash` (C2S), `ProgenitorAction` (C2S), `ProgenitorFX` (S2C) |

### Lobby (`Graveyard Express`)
`ClientReady`, `PingSample`, `Notification`, `PartyCreate`, `PartyJoin`, `PartyLeave`, `PartyReadyToggle`, `PartyStartShift`, `PartyUpdated`, `PartiesListUpdated`, `CurrencyState`, `DismissSettlement`, `HubAction`, `HubState`, `BayAction`, `BayState`, `LobbyPlayerAction`, `LobbyFlashlightAim`, `LobbyFX`, `DailyLoginAction`, `DailyLoginState`, `CodeResult` *(promo codes)*.
