---
kanban-plugin: board
type: planning
status: live
place: both
tags:
  - type/planning
  - status/live
  - place/both
updated: 2026-12-03
---

## Up Next (Prioritized)

- [ ] Script [[Thumper]] (`Monster13_Thumper`) — AI, controller, `BestiaryDefs`, BioSalvage & Wrist Admin spawner
- [ ] Script [[TimberMaw]] (`Monster14_TimberMaw`) — colossal forest/roadside threat AI & controller
- [ ] Expand [[Mothman]] (`Monster15_Mothman`) — optional full roaming/flight AI beyond `MothmanOmen` cues
- [ ] Build ChuteShop Bounty Board & BioSalvage Trophy Wall ([[Van Build, Upgrades & Armory]])
- [ ] Sync stale sections in `Horrorr-Game/GAME_DESIGN.md` (`v728` `FogEnd = 210`, `UltraTreelineCount = 0`)


## UI & Art Polish

- [ ] Create 12+ unique 32×32 dithered pixel Monster Portraits ([[UI Placeholders & AssetCatalog]])
- [ ] Create 16×16 `Icon_Calendar` pixel icon for Lobby `DailyLogin`
- [ ] Consolidate secondary monster HUDs into `StarterGui.PixelGame_MonsterAlerts`
- [ ] Upgrade Main-Game `PromptUIController` circular prompts to 16-bit square pixel keycaps
- [ ] Polish remaining procedural micro-fills (Wrist Admin rows, Hotbar mini-bars, Flip Van sweep, Parcel cracks)


## In Progress



## Done (Recent Ships)

- [x] `v795` Sealed holes under/beside `Road_Bridge` approaches (`BridgeApproachBankNorth/South` + deeper `RiverBank` wedges), cleaned `Workspace.Rig` and all 5 deprecated outdoor `StartArea` boards from spawning/relocating (`MapService` + `RuntimeStudioCleanup`), and tuned Ring 1–3 forest tree density (`6–8 / 6–8 / 5–6`) into a lush, smooth-FPS balance
- [x] `v794` Removed floating yellow manor entry cube (`ManorInsideDropEntryMarker` `Transparency = 1`), purged TTS from `Contraband_HauntedRadio` (TTS now 100% Pip-only + slight Pip TTS volume bump), built 4-layer scary Haunted Manor Curse Surge alarm soundscape (`ManorSurgeKlaxon`, `ManorSurgeBellToll`, `ManorSurgeSub`, `ManorSurgeHeartbeat` + calm ambience duck), and optimized far-from-road forest generation (`FOREST_BORDER_RADIUS 6 -> 3`, Ring 2–3 trims, Ring-1-only shadows, `MAX_SPAWNS_PER_TICK 24 -> 8`, `-44%` chunks / `-65%` distant trees)
- [x] `v790` Playtest polish pack: suppressed oversized local FP player shadow, added `[N]` FP mouse-unlock keybind + cleaned Shift button text, swapped TTS to US Male (`VoiceId = "3"`) restricted strictly to Pip's 2nd warning alarm, widened Haunted Manor spacing (`~2,000+` st from start / `~2,200+` st apart), fixed Creepy Crawlies invisible wall (`BlenderMeshes.CanQuery = false` + `RespectCanCollide = true`) & pinned visible finisher, permanent manor sealing when empty (`0` Crawlies if nobody inside), and muted `WildlifeAmbianceController` + outdoor tension/panic beds inside manors with trimmed volume
- [x] `v788` Rebuilt both Haunted Manors 100% in Blender 5.3 PBR (`Manor_A_GrandFoyer` `119×67×88` & `Manor_B_HearthLodge` `115×65×90`), boosted indoor supplies to `8–12` (Contraband unchanged `2–3`), added ambient horror light flicker + brownout sputters, articulated Blender doors + stream-in open sync, and replaced outdoor ambience/rain inside manors with Medal-matched dark-house interior ambience (`InManorZone`)
- [x] `v783` Walk-Inside 2-Story Haunted Manors (`Manor_A_GrandFoyer`, `Manor_B_HearthLodge`), 4 Cursed Contraband artifacts (`35s` Curse Surge + Crawlie swarm), `10m 40s+` shift timers, `$750+` quotas & scaling `75s+` Corporate Audit sell-off (`ChuteShop` `SELL LOOT / BIO` + Tether + Van physics)
- [x] `v775` Forced First Person in Main Game (kept `[V]` 3rd-person van cam, audited all `Modal` cursor unlocks, `[Y]`/`[U]` Prep shortcuts & FP box carry framing)
- [x] `v738` Optimized `Medium` ForestQuality (`-63%` rendered forest parts, `-98.6%` shadow casters, `12 Hz` foliage throttle) while leaving `High` & `Ultra` untouched
- [x] `v728` Fixed 3rd-person van chase-cam occlusion + far-fog streaming (`StreamingMinRadius = 512`, `Atomic` models)
- [x] `v726` Restored all 11 original high-detail `Ultra` forest prefabs
- [x] Built 8 Antigravity Skills + absorbed VFX, Weight Painting, PS1 Low-Poly & Horror Lighting tutorials
- [x] Set up Obsidian Vault (`00 - Dashboard`), Global Rules, Dataview, Kanban & Tasks




%% kanban:settings
```
{"kanban-plugin":"board","list-collapse":[false,false,false,false]}
```
%%
