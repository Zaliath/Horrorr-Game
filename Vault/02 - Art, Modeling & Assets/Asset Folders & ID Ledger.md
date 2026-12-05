---
type: art
status: live
place: both
tags:
  - type/art
  - status/live
  - place/both
  - system/assets
updated: 2026-12-03
---

# Asset Folders & Verified `rbxassetid://` Ledger

Back to [[00 - Dashboard]] · Related: [[Blender 5.3 to Roblox Pipeline]] · [[Monsters Index]]

---

## 1. GitHub `Horrorr-Game/Assets/` Directory Map (18 Folders)
| Folder | Files | Contents | Studio Destination |
| --- | --- | --- | --- |
| `Animations/` | 4 | `R6_Locomotion.blend`, `R6_Walk.fbx`, `R6_Run.fbx`, keyframes JSON | `ReplicatedStorage.Assets.Animations` |
| `audio/` | 12 | Custom local WAVs (`FactoryTheme_HappyUnsettling`, `ManorInteriorAmbience`, `Purge*`, `MonsterMorph/`) — *keep untracked in git!* | Uploaded to Roblox → `ReplicatedStorage.Assets.Sounds` |
| `blender/` | 109 | Working local `.blend` & intermediate exports — *keep untracked in git!* | Local Blender archive |
| `ColossalConcept/` | 10 | Colossal Skinwalker concept renders & source files | `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker` |
| `EncounterBoard/` | 8 | Encounter/dispatch board models & textures | `Workspace.StartArea` / `LobbyMap` |
| `Flashlights/` | 27 | `Flashlights_All4.blend`, 4 Cycles PBR-baked `.fbx` models (`Lv0` `rbxassetid://88675404558374`, `Lv1` `rbxassetid://136153476446131`, `Lv2` `rbxassetid://130229024967486`, `Lv3` `rbxassetid://133728733335429`), `1024×1024` maps & 5 studio renders | `ReplicatedStorage.Assets.Tools.FlashlightModels` & `ChuteShop.ItemTemplates` |
| `ForestOverhaul/` | 14 | `ForestPack1_Trees`, `ForestPack2_Foliage`, `ForestPack3_Props` (`.blend`/`.fbx`/`.glb` + matte PBR + renders) | `ReplicatedStorage.Assets.Forest` (11 prefabs) |
| `HauntedManors/` | 52+ | `Manor_A_GrandFoyer` & `Manor_B_HearthLodge` (`.blend`/`.fbx`/`.glb` + `PBR/` 12 `1024px` sets + 6 Cycles renders + metadata) + 4 Cursed Contraband artifacts (`v788`) | `ReplicatedStorage.Assets.HauntedManors` |
| `Houses/` | 11 | `House_A_Cabin`, `House_B_Suburban`, `House_C_Ranch` | `ReplicatedStorage.Assets.MapModels.HorrorKit_Houses` |
| `Landmarks/` | 10 | `CoveredBridge`, `PoliceRoadblock`, `BurningWreck` | `ReplicatedStorage.Assets.MapModels.HorrorKit_Props` |
| `Lobby/` | 33 | `LobbyKit.blend` (20 PBR Lot 04 depot/bay/shop models) | Lobby `ReplicatedStorage.Assets.LobbyKit` |
| `Mascots/` | 19 | [[Mascots & Corporate Lore|Pip & Parcel]] Blender 5.3 PBR mascots + bunker | `Workspace.Factory.PipMascot`, Lobby `ParcelMascot` |
| `Monsters/` | 7 | `GraveyardExpress_Monsters.blend`, `Monster1..6.fbx` | `ReplicatedStorage.Assets.Monsters` (22 models) |
| `Props/` | 10 | `DeadTrees.blend`/`.glb` (8 dead trees), `ForestProps.blend`/`.glb` (15 PBR props + atlas/normal/ORM) | `ReplicatedStorage.Assets.MapModels.HorrorKit_Props` |
| `ReturnChute/` | 10 | `GraveyardExpress_ReturnChute.blend` + PBR maps & renders | `Workspace.StartArea.DeliveryChute` |
| `Roads/` | 3 | `NewRoads.blend`/`.glb`, `HorrorKit_RoadAtlas.png` | `ReplicatedStorage.Assets.MapModels.HorrorKit_Roads` |
| `SpireStalker/` | 14 | `SpireStalker.blend`, `_Roblox.fbx`/`.glb`, 4 preview renders, `audio/` | `ReplicatedStorage.Assets.Monsters.SpireStalker` |
| `UI/` | 62 | `PixelCRT/` 59 pixel PNGs, preview sheets, `manifest.json` | `ReplicatedStorage.Assets.PixelUI` |
| `VanConcept/` | 9 | `GraveyardExpress_VanConcept.blend`, `.fbx`, PBR maps, renders | Reference / `Workspace.DeliveryVan` |

---

## 2. Verified `ReplicatedStorage.Assets.Sounds` Audio IDs (Live Studio)
| Sound Name | Asset ID | Used By |
| --- | --- | --- |
| `Roar` / `Roar_SpireStalker` | `rbxassetid://138299756689842` | [[SpireStalker]] (enrage / hunt roar) |
| `TreeLeap` | `rbxassetid://84408344277906` | [[SpireStalker]] (canopy vault + branch snap) |
| `JointCreak` | `rbxassetid://109799169444765` | [[SpireStalker]] (creaking spider joint / head-cock) |
| `Step` | `rbxassetid://101062873497448` | [[SpireStalker]] (heavy forest footstep) |
| `VanSlam` | `rbxassetid://117786614232695` | [[SpireStalker]] (frustrated van retreat / slam) |
| `Roar_ColossalChaser` | `rbxassetid://83130791901616` | [[Colossal Chaser]] |
| `Roar_CreepyCrawlie` | `rbxassetid://108782678403113` | [[CreepyCrawlies]] |
| `Roar_FeralSlasher` | `rbxassetid://78995911721384` | Feral / slashing threats |
| `Roar_PhantomSemi` | `rbxassetid://117384995706556` | [[PhantomSemi]] |
| `Roar_StareFogPhantom` | `rbxassetid://125843600637212` | [[StareMonster]] / [[Fogwardens]] |

## 3. Verified Ambient Rain & Shared Texture IDs
| Asset | Asset ID | Notes |
| --- | --- | --- |
| Rain — `DrizzleLoop` | `rbxassetid://9112857056` | ProSoundEffects light outdoor drizzle (`RainController`) |
| Rain — `HeavyStormLoop` | `rbxassetid://9112853286` | Heavy storm / Chaser pursuit surge (`2.2` out / `1.25` in van) |
| Rain — `StormWashLoop` | `rbxassetid://9112856394` | Wind-blown storm wash (`1.4` out / `0.80` in van) |
| Rain — `InteriorMuffledLoop` | `rbxassetid://9112852671` | Van cab roof-drum muffled rain (`1.85` + `+6 dB` low end) |
| Road Formations UV Atlas | `rbxassetid://116369928377682` | Shared `TextureID` across all 8 Blender road meshes |

## 4. `ReplicatedStorage.Assets.Forest` Prefabs (11 Live Models, Restored `v726` + `Atomic` `v728`)
- **Trees (`ModelStreamingMode = Atomic`):** `Tree_HorrorPine_Sagging` (159 parts), `Tree_GnarledOak_Mossy` (44), `Tree_DeadwoodSpire_Bent` (35), `Tree_SnappedHollow_Lichen` (29).
- **3D Client Foliage (Pooled):** `Foliage_GrassTuft_3D` (15 parts / 14 blades), `Foliage_WoodlandFern` (14), `Foliage_BriarShrub_Dark` (27 parts w/ `Prop_BrambleBush_Dead` core).
- **Storytelling Props (`ModelStreamingMode = Atomic`):** `Prop_BarbedFence_Rusted` (40), `Prop_FallenLog_ShelfFungi` (11), `Prop_TrailSign_Weathered` (9), `Prop_MossyBoulder_Cluster` (4 PBR meshes).
