# Devlog

## 2026-11-19  EAntigravity
- **Summary of Changes:** Renamed `GAME DESIGN.md` to `GAME_DESIGN.md` to match the filename referenced in `GEMINI.md`, `CLAUDE.md`, and `README.md`. Added `.gitignore` for `.DS_Store` and `Thumbs.db` and untracked `.DS_Store`.
- **Studio Paths Modified/Created:** None (repository housekeeping only).
- **New Dependencies:** None.
- **Next Steps / Known Issues:** `GAME_DESIGN.md` is currently empty and ready to be populated with the core game design doc.

## 2026-11-19  ERiplatki (via Claude)
- **Summary of Changes:** Documentation only, no game code changed. Populated `GAME_DESIGN.md` with a draft based on the live Studio places (verified items only; TODO sections left for the team). Added the baseline of existing systems below so nobody duplicates them.
- **Studio Paths Modified/Created:** None.
- **Existing Systems Found (baseline, "The game part", placeId 93445054108906):**
  - Framework: `ServerScriptService.Server` (Bootstrap, Core/{ServiceList,Scheduler,Net}, Services/{DataService,MonetizationService,ReplicationService,AntiExploitService}), `ProfileStore`, `BanService`, `AntiCheat`, `Cmdr`.
  - Game scripts: `ServerScriptService.DeliveryChute`, `ServerScriptService.StartAreaShops`, `Workspace.DeliveryVan.VanDrive`, `StarterPlayer.StarterPlayerScripts.VanDriverClient`.
  - Shared: `ReplicatedStorage.Shared` (Loader, Enums, Types, Util, NetDefs, Config), `ReplicatedStorage.Packages` (Trove, Signal, SignalPlus, Janitor, DataServiceTyped).
- **New Dependencies:** None created. Already in use, do not recreate:
  - RemoteEvents (`ReplicatedStorage.Remotes`): `DevRemote`, `OpenShop` (server to client, arg: ShopId string).
  - CollectionService tags: `DeliveryBox` (spawned boxes), `ShopPrompt` (ProximityPrompts carrying a `ShopId` attribute).
  - ShopIds: `VanUpgrades`, `PersonalUpgrades`, `Weapons`, `Stamina`, `Gear`.
  - Attributes: DeliveryVan `MaxCargoBoxes`, `CargoBoxes`, `Scale`, `DriveSign`, `SteerSign`; DeliveryBox `InVan`.
  - Collision groups: `VanBody`, `VanWheel`.
  - DataStore keys: none found in game scripts (store names are presumably set inside `DataService`; not yet checked).
- **Next Steps / Known Issues:**
  - Shop UI is not built: nothing on the client listens for `OpenShop`.
  - Verify `VanDrive` does not anchor van-attached parts (Moving Van Physics Rule). Not checked yet.
  - `GAME_DESIGN.md` is a draft: the team must fill in the TODO sections (core loop, threats, economy, progression).
  - "THE horror driving game" (placeId 124598324996118) was only inspected at the ServerScriptService/ReplicatedStorage level; it has the same framework but not the van/start-area content.

## 2026-11-19  EClaude (second session)
- **Summary of Changes:** Session start sync (pulled, read docs, inspected live Studio via the Server datamodel because Studio was in Play mode). Merged the planned design from the project owner (core loop, procedural map, monsters, upgrades, co-op) into the existing GAME_DESIGN.md draft as "Planned" sections. No Studio changes were made.
- **Studio Paths Modified/Created:** None.
- **New Dependencies:** None created. Note: a Play-mode (Server) view showed extra remotes in `ReplicatedStorage.Remotes` (`ClientReady`, `PingSample`, `Notification`, and randomly named `VYUCVTYJIDVADSUTPCV`) that the Edit-mode baseline above does not list; they may be created at runtime. Verify in Edit mode before reusing or removing them.
- **Next Steps / Known Issues:** Inspect `Workspace.DeliveryVan` and `ForestRoadMap` in detail before building the procedural generator. Confirm what the `VYUCVTYJIDVADSUTPCV` remote is for before adding new remotes. Git is not on PATH on this machine; Claude used GitHub Desktop's bundled git (`%LOCALAPPDATA%\GitHubDesktop\app-3.7.0\resources\app\git\cmd\git.exe`), and the `app-3.7.0` folder name changes when GitHub Desktop updates.

## 2026-11-19  EAntigravity
- **Summary of Changes:** Built the seeded HorrorKit procedural map system and end-to-end delivery shift gameflow (`Prep` ↁE`Active` ↁE`Return` ↁEpayout & next shift), live in-cab `TrackerScreen` radar/address/ETA/speed updates, `ShiftHUD`, package grab/carry/drop/deliver flow, and fixed `AntiExploitService` to exempt seated van players (boost speed 140 > 120 cap). Also identified the previously mysterious runtime remote (`VYUCVTYJIDVADSUTPCV`) as `ServerScriptService.AntiCheat` renaming `ReplicatedStorage.Remotes.DevRemote` at runtime.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.NetDefs` (modified)
  - `ServerScriptService.Server.Services.AntiExploitService` (modified)
  - `ServerScriptService.Server.Core.ServiceList` (modified)
  - `ServerStorage.Modules.ProceduralRoadGraph` (created)
  - `ServerStorage.Modules.ChunkBuilder` (created)
  - `ServerScriptService.Server.Services.MapService` (created)
  - `ServerScriptService.Server.Services.PackageService` (created)
  - `ServerScriptService.Server.Services.ShiftService` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
- **New Dependencies:**
  - Remotes (`NetDefs` / `ReplicatedStorage.Remotes`): `ShiftState` (S2C), `ShiftAction` (C2S: `"StartShift"`, `"DropPackage"`, `"ReturnToWarehouse"`, `"ResetVan"`).
  - Tags: `EmergencyBox` (auto-loaded shortfall cargo boxes, also tagged `DeliveryBox`).
  - Attributes: Player `CarryingPackage` (boolean); DropoffPad `StopHouseId` (number), `StopAddress` (string); DeliveryBox `DroppedBox` (boolean).
  - Runtime Folders/Parts: `Workspace.ProceduralMap`, `Workspace.StartAreaGround`, `ServerStorage.LegacyHandbuiltMap` (runtime archive of `ForestRoadMap`, `Houses`, `MapModels`).
  - `leaderstats`: `Cash`, `Deliveries`, `Shifts` (`IntValue`s).
- **Next Steps / Known Issues:**
  - Legacy `ForestRoadMap`, `Houses`, and `MapModels` remain intact in Edit mode and are archived to `ServerStorage.LegacyHandbuiltMap` only at runtime.
  - `HorrorKit_Houses` (`Default` CollisionFidelity) blocks stepping directly onto porches (~4.2 studs out); `DeliverPrompt` uses `MaxActivationDistance = 14` with `RequiresLineOfSight = false` so front-of-porch delivery works reliably.
  - Monster systems, Shop UI (`OpenShop`), and `DataService` persistent cash/upgrade saves remain to be hooked into `ShiftService` / `MapService`.

## 2026-11-19  EAntigravity (box pickup bounds & prompt filtering)
- **Summary of Changes:** Restricted van package pickups (`InVan == true`) so `PickupBoxPrompt` only appears when the player's `HumanoidRootPart` is physically inside `DeliveryVan.Cargo` (hidden outside the van and on the roof), enforced the same cargo-bounds check server-side in `PackageService`, and hid all `DeliveryBox` `PickupBoxPrompt`s on the client while the player is carrying a box (`CarryingPackage == true`) without disabling van door, seat, delivery, dispatch, or shop prompts.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.Util.VanCargo` (created)
  - `ServerScriptService.Server.Services.PackageService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController` (modified)
- **New Dependencies:** None (uses existing `DeliveryBox` tag, `InVan`/`DroppedBox` attributes, and player `CarryingPackage` attribute).
- **Next Steps / Known Issues:** Verified in Play mode across all 5 scenarios (outside van, roof, inside cargo, carrying, and dropped/returned); Studio returned to `Edit` mode.

## 2026-11-20  EAntigravity (Cmdr admin commands & Backpack toggle)
- **Summary of Changes:** Added Cmdr admin commands (`fly`/`togglefly`, `unfly`, `setspeed`/`speed`/`ws`/`walkspeed`, `setcash`/`cash`/`setmoney`), added `ShiftService:SetCash` so cash edits sync both `leaderstats.Cash` and `ShiftHUD`, exempted flying players and server-set `WalkSpeed` values in `AntiExploitService`, disabled Roblox's default `Enum.CoreGuiType.Backpack` inventory UI so pressing `` ` ``/`~` opens Cmdr cleanly, and guarded `CmdrController` startup until `StarterGui.Cmdr` finishes replicating so `Window` never yields on missing GUI children.
- **Studio Paths Modified/Created:**
  - `ServerScriptService.Cmdr.Commands.fly` & `flyServer` (created)
  - `ServerScriptService.Cmdr.Commands.unfly` & `unflyServer` (created)
  - `ServerScriptService.Cmdr.Commands.setspeed` & `setspeedServer` (created)
  - `ServerScriptService.Cmdr.Commands.setcash` & `setcashServer` (created)
  - `ServerScriptService.Server.Services.ShiftService` (modified)
  - `ServerScriptService.Server.Services.AntiExploitService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.CmdrController` (modified)
- **New Dependencies:**
  - Player attributes: `AdminFly` (boolean), `AdminFlySpeed` (number), `AdminWalkSpeed` (number).
- **Next Steps / Known Issues:** Verified in Play mode (`Backpack` CoreGui disabled, `setspeed`, `setcash`, `fly`, `unfly`) with zero console errors or warnings; Studio returned to `Edit` mode.

## 2026-11-20  EAntigravity (VanController, ShopService, ChuteService & Driving Feel Overhaul)
- **Summary of Changes:**
  - Converted standalone van client scripts (`VanDriverClient`, `VanFirstPerson`, `VanSeatSwitch`, `VanControls`) into a unified `Loader`-managed `VanController` with public API & signals (`OnSeatChanged`, `OnChaseCamChanged`, `GetVan`, `GetSeatedRole`, `IsDriving`, `IsInVan`, `IsChaseCamActive`, `SetChaseCamBlocked`, `GetSpeedStuds`, `GetSpeedMph`, `GetBoostPercent`, `SwitchSeat`, `ToggleHeadlights`, `ToggleCabLight`, `SetHorn`), preserving `VanStunned` support untouched.
  - Added GTA-style hold-`V` third-person chase camera in `VanController` (smooth spring blend, horizontal heading follow, optional RMB mouse look-around with auto-recenter, wall/ceiling occlusion raycast, clean restore to first-person on release).
  - Smoothed driving feel and fixed getting stuck at bad angles: 4-wheel + center ground checks, speed-sensitive non-linear steering curve (`38°` standstill ↁE`14°` top speed), gentle engine coasting instead of harsh brake lock on throttle release, self-righting roll/pitch upright assist, low-speed crawl & curb-climb assist when wedged, raised `ChunkBuilder.GROUND_TOP_Y` (`0.20` ↁE`0.86`, cutting off-road curb step from `1.26` to `0.60` studs), and made `Prop_DeadGrass_Cluster` and `Prop_TrashDebris_Pile` `CanCollide = false`.
  - Converted `ServerScriptService.StartAreaShops` ↁE`ShopService` and `ServerScriptService.DeliveryChute` ↁE`ChuteService` (registered in `ServiceList`, accessible via `Loader.Get(...)`) and removed the 6 replaced standalone scripts.
  - Updated `GEMINI.md`, `CLAUDE.md`, and `README.md` to standardize on `Loader`-managed Services/Controllers and avoid standalone scripts unless literally needed.
- **Studio Paths Modified/Created:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
  - `ServerScriptService.Server.Services.ShopService` (created)
  - `ServerScriptService.Server.Services.ChuteService` (created)
  - `ServerScriptService.Server.Core.ServiceList` (modified)
  - `ServerStorage.Modules.ChunkBuilder` (modified)
  - Removed replaced standalone scripts: `ServerScriptService.StartAreaShops`, `ServerScriptService.DeliveryChute`, `StarterPlayer.StarterPlayerScripts.VanDriverClient`, `VanFirstPerson`, `VanSeatSwitch`, `VanControls`.
- **New Dependencies:** None (reuses existing `OpenShop`, `DeliveryBox`, `ShopPrompt`, `VanStunned`, `SwitchSeat`, `VanControl`).
- **Next Steps / Known Issues:** Verified in Play mode (`Loader` healthy, `VanController` HUDs & `DriverSeat` session, `ShopService` `OpenShop` firing, `ChuteService` lamp & `MaxCargoBoxes = 24`, `grassTop = 0.86`, `0` colliding clutter, zero console errors) and visually inspected bay-to-road seam. `WindowMonsterController` was left untouched and can optionally migrate to `Loader.Get("VanController")` in a future pass.

## 2026-11-20  EAntigravity (6 Rigged PS1 Horror Monster Models + Docs Sync)
- **Summary of Changes:**
  - Built 6 distinct, low-poly retro PS1 atmospheric horror monster models in Blender (matching the pale-flesh / crimson-joint / void-black-shroud / bone-mask reference style), each organized in its own Blender Collection (`Monster1_Chaser` through `Monster6_Skinwalker`), Metric `1.0` scale, origin grounded at bottom-center between feet `(0, 0, 0)`, facing `-Y`, all transforms applied, outward-recalculated normals, and non-overlapping Smart UV Project (`island_margin = 0.02`):
    - `Monster1_Chaser` (Road Pursuer  E`4.86 ÁE1.92 ÁE3.90 m`, `1,662` verts / `1,839` faces): towering hunched sprint predator with jagged black hood, oval porcelain mask, exposed crimson ribs, dangling rags, and spider-long clawed arms.
    - `Monster2_Window` (Passenger Window Ambush  E`1.37 ÁE1.40 ÁE2.09 m`, `1,217` verts / `1,324` faces): lean hunched door/window clinger with unhinged needle-tooth jaw, dorsal spines, and hooked talons.
    - `Monster3_Stare` (Passenger Seat / Rear-View Apparition  E`0.72 ÁE0.50 ÁE2.63 m`, `1,086` verts / `1,147` faces): tall gaunt rigid humanoid in tattered black shroud with oversized hollow black sockets and glowing pale pinpoint eyes.
    - `Monster4_Gremlin` (Dashboard / Headlight Saboteur  E`0.98 ÁE1.05 ÁE1.18 m`, `1,103` verts / `1,291` faces): small crouched 3-eyed hood/wiper saboteur with twin jagged ears, crimson back spikes, and spindly wire-shredding claws.
    - `Monster5_Cargo` (Back-of-Van Stowaway  E`1.66 ÁE1.87 ÁE1.40 m`, `1,935` verts / `2,128` faces): crouched spider-like cargo crawler sized for the van cargo bay (`1.40 m` tall), crooked 6-eyed porcelain mask with mandibles, 4 arching spider-chitin back appendages, and box-ripping foreclaws.
    - `Monster6_Skinwalker` (Road Decoy / Stalker  E`1.14 ÁE0.63 ÁE2.87 m`, `2,023` verts / `1,976` faces): tall uncanny humanoid/deer hybrid with bleached deer skull, asymmetrical branching antlers, hollow headlight-glint sockets, slack toothed jaw, tattered black pelt mantle, overly long motionless arms, and digitigrade hooved deer legs.
  - Rigged every monster with an exact 16-bone Roblox R15-compatible Armature (`HumanoidRootPart` ↁE`LowerTorso` ↁE`UpperTorso` ↁE`Head`, plus `Left/Right` Upper/Lower Arm, Hand, Upper/Lower Leg, Foot) with clean part-aware vertex weights and `0` unskinned vertices across all 6 models.
  - Exported each monster individually as `.fbx` (`Selected Objects Only`, `Apply Transform` enabled, `Leaf Bones` disabled, `axis_forward='-Z'`, `axis_up='Y'`) and saved the master scene to `Assets/Monsters/GraveyardExpress_Monsters.blend`.
  - Updated `GAME_DESIGN.md` with Monster #6 (`Skinwalker`) and asset references under `Assets/Monsters/`.
  - Updated `GEMINI.md`, `CLAUDE.md`, and `README.md` with team rules to keep `GAME_DESIGN.md` updated whenever new ideas are proposed and to sync AI instruction files across agents whenever workflow rules change.
- **Studio Paths Modified/Created:** None (Blender asset creation and repository docs only; no Roblox Studio scripts edited).
- **Repository Files Added/Modified:**
  - `Assets/Monsters/Monster1_Chaser.fbx` (created)
  - `Assets/Monsters/Monster2_Window.fbx` (created)
  - `Assets/Monsters/Monster3_Stare.fbx` (created)
  - `Assets/Monsters/Monster4_Gremlin.fbx` (created)
  - `Assets/Monsters/Monster5_Cargo.fbx` (created)
  - `Assets/Monsters/Monster6_Skinwalker.fbx` (created)
  - `Assets/Monsters/GraveyardExpress_Monsters.blend` (created)
  - `GAME_DESIGN.md`, `GEMINI.md`, `CLAUDE.md`, `README.md`, `DEVLOG.md` (modified)
- **New Dependencies:** Shared Blender PBR material slots (`Mat_PaleFlesh`, `Mat_CrimsonFlesh`, `Mat_VoidBlack`, `Mat_BoneMask`, `Mat_DarkBone`, `Mat_GlowEye`); 16-bone R15 skeleton naming ready for Roblox Studio 3D Importer & Animation Editor.
- **Next Steps / Known Issues:** Import the 6 `.fbx` models into Roblox Studio via the **3D Importer** (`Avatar` / `R15` rig), store them under `ReplicatedStorage.Assets.Monsters`, author animations in Animation Editor, and connect them to `MonsterService` / client monster controllers.

## 2026-11-20  EAntigravity (Agent Self-Improvement Loop Setup)
- **Summary of Changes:**
  - Created `LESSONS.md` to establish a cross-agent self-improvement loop across Antigravity and Claude sessions, and seeded it with initial verified rules + reasons mined from `DEVLOG.md` and saved session logs (Roblox Studio MCP datamodel/timeout pitfalls, `AntiCheat` runtime remote renaming, `Cmdr`/Service-Controller conventions, `AntiExploitService` exemptions, `HorrorKit_Houses` porch collision bounds, Blender MCP field/orphan-purge gotchas, and Git non-interactive push / Windows PATH handling).
  - Updated `GEMINI.md`, `CLAUDE.md`, and `README.md` so every new agent reads `LESSONS.md` before starting, audits recent saved run logs every run or so to capture failures/wasted tokens/corrections as short rules with reasons, and fixes or removes any rule that turns out wrong.
- **Studio Paths Modified/Created:** None (repository workflow & documentation only).
- **Repository Files Added/Modified:**
  - `LESSONS.md` (created)
  - `GEMINI.md`, `CLAUDE.md`, `README.md`, `DEVLOG.md` (modified)
- **New Dependencies:** None.
- **Next Steps / Known Issues:** Every future Antigravity and Claude session should read `LESSONS.md` on startup and keep it pruned and updated as new issues are discovered or resolved.

## 2026-11-20  ERiplatki (via Claude) (Cab door furniture now rides with the doors)
- **Summary of Changes:** Fixed door decorations on the delivery van not sticking to the doors. `VanDrive` now attaches all cab door furniture, door seam trim, and cab livery stripes to the appropriate door, and applies the existing door-open collision handling to the added parts. Body trim remains attached to the chassis; rear doors and the sliding door are unchanged. No parts are anchored at runtime; new parts are welded to door roots with `WeldConstraint`s.
- **Studio Paths Modified/Created:**
  - `Workspace.DeliveryVan.VanDrive` (modified, "The game part" placeId 93445054108906)
- **New Dependencies:** None (no new remotes, tags, attributes or DataStore keys).
- **Next Steps / Known Issues:** Verified in Play mode: all 68 door parts are welded to their own door and sampled furniture moved with zero drift; no van-related console errors. Not visually inspected in-game from a player camera. Rear hinge barrels (`RearDoors.RearHinge*`) and running boards (`Cab.StepL/R`) deliberately stay on the body.

## 2026-11-20  ERiplatki (via Claude) (Verified existing driver/passenger animation system, no code changes)
- **Summary of Changes:** No code changed. Asked to add avatar hand/leg animations in the van (hands on the steering wheel, feet on gas/brake, hands reaching for door handles, visible to all players). Inspected live Studio and found this already exists and is registered: `VanAnimController` (client) plus the `VanDrive` pose relay and `announceReach`. It was not mentioned in the devlog before, so it is documented here as baseline.
  - Wheel turns and gas/brake pedals move from `PoseSteer` / `PoseGas` / `PoseBrake` van attributes (driver client relays input via `DeliveryVan.VanControl` "Pose"; every client smooths and animates).
  - Driver avatar grips the wheel with both hands and works the pedals (right foot gas/brake, left foot dead pedal). R15 uses `IKControl`; R6 (this game's current rig) uses a Motor6D aim solver in `PreSimulation`.
  - Door handle reach: `VanDrive` sets Player attributes `VanReachDoor` (`CabL`, `CabR`, `Slide`, `RearL`, `RearR`) and `VanReachSeq` when a handle prompt is triggered; each client reaches the nearest hand toward that handle for ~1.2s.
- **Studio Paths Modified/Created:** None.
- **New Dependencies:** None created. In use, do not recreate: Player attributes `VanReachDoor`, `VanReachSeq`; van attributes `PoseSteer`, `PoseGas`, `PoseBrake`; Attachments `VanAnimGripR/L`, `VanAnimFootR/L`, `VanAnimReachTarget`.
- **Next Steps / Known Issues:** Play-mode check (R6 avatar seated in `DriverSeat`): both hands within ~0.2 studs of the wheel grips, right foot ~0.13 and left foot ~0.44 studs from their pedals, zero `VanAnimController` warnings. Door reach was triggered via the attributes but not cleanly confirmed (the van rolled away during the test) and nothing was inspected visually from a player camera. R6 arms are one rigid limb, so they point at far handles instead of bending (only R15 bends via IK). Passengers do not get hand/foot posing in their seat; only the driver does.

## 2026-11-20  ERiplatki (via Antigravity) (Standardized attribution and commit conventions)
- **Summary of Changes:** Updated `GEMINI.md` to formally document attributing all devlog entries to `Riplatki (via Antigravity)` and tagging commits with `(Riplatki)` to match `CLAUDE.md`.
- **Studio Paths Modified/Created:** None.
- **Repository Files Added/Modified:** `GEMINI.md`, `DEVLOG.md`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** Ready for next gameplay or Studio task.

## 2026-11-20  ERiplatki (via Antigravity) (First-person limb visibility, passenger pose, wheel/pedal & door reach overhaul)
- **Summary of Changes:**
  - Fixed avatar limbs being completely invisible in first-person camera mode (`Enum.CameraMode.LockFirstPerson`) by setting `LocalTransparencyModifier = 0` on arms and legs each frame in `RenderStepped` for seated players while keeping `Head` hidden (`LTM = 1`), allowing players to clearly see their own hands and legs on the wheel and pedals.
  - Hardened R6 limb aiming in `VanAnimController` with fallback tip vectors (`Vector3.new(0, -1.5, 0)` for arms, `Vector3.new(0, -2.0, 0)` for legs) so avatars missing attachments like `LeftGripAttachment` or `RightFootAttachment` no longer abort rig initialization.
  - Added passenger seat resting poses (`VanAnimPassGripR/L` on knees/lap and `VanAnimPassFootR/L` on floorboards) and replicated passenger seating detection across clients.
  - Disambiguated `Workspace.DeliveryVan.Seats.FrontPassengerSeat` from rear cargo bench seats in `VanDrive` and `VanAnimController`, fixing the right cab door ("Ride shotgun") and seat switching ([C]).
  - Polished door handle reaches (`VanReachDoor` & `VanReachSeq`) for driver door (`CabL`), passenger door (`CabR`), sliding door (`Slide`), and rear doors (`RearL`/`RearR`): smooth reach in, handle hold, and ease-out return for both seated occupants and nearby players outside the van.
  - Updated `solveRigs()` execution to run on both `PreSimulation` and `RenderStepped` to prevent engine animation updates from overriding transforms before rendering.
- **Studio Paths Modified/Created:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController` (modified)
  - `Workspace.DeliveryVan.VanDrive` (modified)
  - `Workspace.DeliveryVan.Seats.FrontPassengerSeat` (renamed from `PassengerSeat`)
- **Repository Files Added/Modified:**
  - `LESSONS.md` (modified)
  - `DEVLOG.md` (modified)
- **New Dependencies:**
  - Attachments on van/chassis: `VanAnimPassGripR`, `VanAnimPassGripL`, `VanAnimPassFootR`, `VanAnimPassFootL`.
- **Next Steps / Known Issues:** Verified in live Play mode across all scenarios: driver first-person hands turning steering wheel through 150° lock, pedal travel between gas/brake (3.2 stud foot shift), passenger lap pose and `CabR` reach, and outside sliding door reach. Studio returned cleanly to `Edit` mode.

## 2026-11-20  ERiplatki (via Antigravity) (Adjusted cab seating posture: torso back, head/camera forward)
- **Summary of Changes:**
  - Moved the seated torso back naturally against the seat backrest by reducing `CAB_SEAT_SHIFT` from `0.5` to `0.15` in `VanDrive`, stopping the chest from being shoved forward into the wheel and camera.
  - Dynamically leaned the avatar's `Neck` joint forward (~`0.45` studs along `-Z` in torso space) in `VanAnimController` while seated, positioning the head and eyes naturally forward over the chest (like a real driver over the steering wheel) and smoothly returning to default standing posture upon getting out.
  - Configured first-person camera in `VanController` to keep `CameraSubject` anchored to `Humanoid` with a forward eye offset (`hum.CameraOffset = Vector3.new(0, 0.05, -0.3)`), so looking down in first person looks cleanly past the chest and shows only the lower half of the torso (lap/waist) and the legs/pedals without occlusion.
  - Kept `UpperTorso` hidden (`LTM = 1`) and `LowerTorso` visible (`LTM = 0`) for R15 avatars in first person.
- **Studio Paths Modified/Created:**
  - `Workspace.DeliveryVan.VanDrive` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified)
- **Repository Files Added/Modified:**
  - `LESSONS.md` (modified)
  - `DEVLOG.md` (modified)
- **New Dependencies:** None.
- **Next Steps / Known Issues:** Verified in Play mode: looking down now displays the lower torso, thighs, and pedals cleanly with zero chest obstruction; looking ahead frames the wheel, dashboard, and windshield naturally; standing up restores normal neck alignment.

## 2026-11-20  EAntigravity (Fix Van Seat Trap / Movement Lock & Replicate Van Animations to All Players)
- **Summary of Changes:**
  - **Fixed Players Getting Trapped / Unable to Move in & Exiting the Van:**
    - Diagnosed two root causes: (1) Roblox's `AvatarAbilities` / `ControllerManager` (`CharacterContext.JumpAction`) intercepts `Space` before `InputBegan` and skips `Humanoid.Jump`, trapping seated players in `DriverSeat`/`FrontPassengerSeat` with `ActiveController = nil`; (2) inside the enclosed cab, standing up immediately triggered `Seat` touch-to-sit re-seating.
    - Added a server-authoritative `"LeaveSeat"` action on `DeliveryVan.VanControl` in `VanDrive` that temporarily disables `seat.Disabled`, removes `SeatWeld`, clears `hum.Sit = false`, waits for `hum.SeatPart == nil`, and steps the player cleanly outside the open cab door via `char:PivotTo(...)` with wall-clearance raycasting.
    - Added reliable `Space` / `ButtonA` exit detection in `VanController` (edge-detected in the seated `RenderStepped` loop plus `JumpRequest` and `InputBegan`) and restored `VanController`'s cab first-person `CameraOffset = Vector3.new(0, 0.05, -0.3)` (resetting on exit and during hold-`V` chase cam) plus clean third-person zoom release on exit.
    - Fixed `[C]` seat switching (`SwitchSeat`) in `VanDrive` to disambiguate `FrontPassengerSeat` from the 7 rear cargo `PassengerSeat`s, apply `CAB_SEAT_SHIFT = 0.15` to both cab seats, and cleanly wait past Roblox's post-standup sit cooldown before seating into the opposite cab seat.
    - Raised `Workspace.SpawnLocation` flush with `Workspace.Factory.Main_Floor_Slab` (`top = 1.93` vs `slabTop = 1.91`) so avatars no longer spawn slightly clipped into the floor.
  - **Made Van Animations Replicated & Visible to All Players:**
    - Fixed the `VanAnimController:tryBind()` race condition where `refs.control` (`DeliveryVan.VanControl`) cached as `nil` permanently before `VanControl` replicated, causing zero `"Pose"` events to ever reach the Server.
    - Replaced `VanDrive`'s dropping rate-limiter with a `Heartbeat`-flushed `pendingPose` queue (`PoseSteer`, `PoseGas`, `PoseBrake`, `PoseBoost`) plus `0.5s` heartbeat resends from `VanAnimController` so final `{0, 0, 0}` resting poses and late-joiners never desync.
    - Moved neutral `ClosedC0` attributes (`SteerJoint`, `BrakePedalJoint`, `AccelPedalJoint`) and fixed `VanAnim*` target `Attachment`s (`VanAnimGripR/L`, `VanAnimFootR/L`, `VanAnimPassGripR/L`, `VanAnimPassFootR/L`, `VanAnimReachTarget`) onto `VanDrive` (Server) so every client shares identical neutral targets even across `StreamingEnabled` or mid-turn joins.
    - Replicated authoritative seat occupancy (`DeliveryVan` attributes `DriverUserId`/`PassengerUserId` and Player attribute `VanSeatRole`), upgraded R6 limb aiming in `VanAnimController` to an idempotent `Motor6D.C0` solver (relative to saved `defaultC0`, canceling `motor.Transform`) that works identically for local and throttled remote players, fixed headless-driver visibility during hold-`V` chase cam, and synced `DashController` BOOST/BRK displays for passengers via `PoseBoost`/`PoseBrake`.
- **Studio Paths Modified/Created:**
  - `Workspace.DeliveryVan.VanDrive` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.DashController` (modified)
  - `Workspace.SpawnLocation` (repositioned flush with `Factory.Main_Floor_Slab`)
- **Repository Files Modified:** `LESSONS.md`, `DEVLOG.md`.
- **New Dependencies:**
  - `DeliveryVan` attributes: `DriverUserId`, `PassengerUserId`, `PoseBoost` (in addition to existing `PoseSteer`, `PoseGas`, `PoseBrake`).
  - `Player` attribute: `VanSeatRole` (`"Driver"` | `"Passenger"` | `nil`).
  - Joint attribute: `ClosedC0` on `SteerJoint`, `BrakePedalJoint`, `AccelPedalJoint`.
  - `VanControl` remote action: `"LeaveSeat"` (C2S, valid for both driver and passenger).
- **Next Steps / Known Issues:**
  - Verified live in Play mode: `DriverSeat` pose relay (`PoseSteer=0.7, PoseGas=0.7` -> clean `0, 0` flush), `[C]` seat switch to `FrontPassengerSeat`, `Space` exit cleanly stepping outside the door (`State=Running`, `CM.Active=GroundController`, `Neck.C0` & `Head.LTM` restored) followed by free walking with `W`, and a simulated remote driver dummy observed from outside tracking full `150°` wheel turn and gas→brake foot travel with zero van script errors.
  - Note: During the final Play run, Studio console logged an unrelated parse error from a live Team Create edit in `ServerStorage.Modules.Monsters.WindowMonster:290` (`Ambiguous syntax: ... use ';' to separate statements`), which blocked `Server.Bootstrap` / `ServiceList` from loading; left untouched to avoid stepping on active teammate monster work.

## 2026-11-20  ERiplatki (via Antigravity) (3D Articulated Window Monster, 4-Phase Animation & FrontPassengerSeat Fix)
- **Summary of Changes:**
  - Replaced the invisible 2D `SurfaceGui` silhouette (which was occluded behind `SideGlassL/R`'s `Enum.Material.Glass`!) with a real, opaque 110-part **3D articulated Window Monster model** stored at `ReplicatedStorage.Assets.Monsters.Monster2_Window` matching the PS1 horror aesthetic: hunched void-black shrouded body with exposed crimson ribs and dorsal spines, gaunt bone-pale skull with sunken sockets and pinpoint glowing `Neon` eyes + face `PointLight`, hinged unhinging lower jaw packed with needle teeth, and two articulated spidery arms with hooked bone talons.
  - Upgraded `WindowMonsterController` to animate the 3D monster via single-call `workspace:BulkMoveTo` (zero physics load on the moving van, synchronized across all clients via replicated attributes, and auto-compatible with an imported Blender FBX replacement at `ReplicatedStorage.Assets.Monsters.Monster2_Window`):
    - **Climb-up:** claws hook onto the window sill and the skull rises from below the door to eye level.
    - **Stalk & Tap:** peers side-to-side into the cab, creeps closer without clipping the glass, periodically raps/taps claws on the window pane with spatial audio cues, unhinges its needle-tooth jaw wider, and flares its eyes & light from pale bone-white to pulsing blood crimson.
    - **Repelled climax (`WindowThreatEvent = "Repelled"`):** violently recoils away from the slamming roller blind and tumbles off the side of the van into the dark.
    - **Attack / Breach climax (`WindowThreatEvent = "Attack"`):** violently lunges straight through the window into the cab with slashing claws and wide-open jaw before yanking back as the van stalls.
  - Migrated `WindowMonsterController` onto `Loader.Get("VanController")` and `Loader.Get("AudioController")`, fixed stun camera shake so it preserves `VanController`'s seated forward `CameraOffset`, refined the side vignette so the monster stays clearly visible through the window, and added a 0.28s client debounce on `WindowCover` to prevent `AntiExploit` `MinInterval` warnings when mashing `[Z]`/`[X]`.
  - Fixed `WindowMonster` and `WindowMonsterController` looking up `"PassengerSeat"` (which hit rear cargo seats) instead of `"FrontPassengerSeat"`, restoring passenger `[Z]`/`[X]` cover controls.
  - Added server climax event attributes (`WindowThreatEvent`, `WindowThreatEventSide`, `WindowThreatEventTime`, `WindowThreatEventSeq`), `MonsterService:TriggerWindowMonster` / `ForceWindowAttack` / `ClearWindowMonster`, and the `Cmdr` admin command `windowmonster` (`wm`, `spawnwindow`) for instant testing (`windowmonster L|R|random|attack|clear`).
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Assets.Monsters.Monster2_Window` (created)
  - `ServerStorage.Modules.Monsters.WindowMonster` (modified)
  - `ServerScriptService.Server.Services.MonsterService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.WindowMonsterController` (modified)
  - `ServerScriptService.Cmdr.Commands.windowmonster` & `windowmonsterServer` (created)
- **Repository Files Added/Modified:**
  - `LESSONS.md` (modified)
  - `DEVLOG.md` (modified)
- **New Dependencies:**
  - Replicated `DeliveryVan` attributes: `WindowThreatEvent`, `WindowThreatEventSide`, `WindowThreatEventTime`, `WindowThreatEventSeq`.
  - Optional custom SFX names supported in `ReplicatedStorage.Assets.Sounds`: `WindowMonsterAppear`, `WindowMonsterTap`, `WindowMonsterRepel`, `WindowMonsterAttack` (falls back cleanly to built-in `rbxasset://sounds/` spatial cues).
- **Next Steps / Known Issues:** Verified visually in live Play mode via inside-cab screenshot: skull, glowing crimson eyes, unhinging needle-tooth jaw, ribs, and gripping spidery hands render cleanly through `SideGlassL` with zero glass clipping and zero console errors (the earlier `WindowMonster:290` syntax note above was immediately resolved during the same session). Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

## 2026-11-20  EAntigravity (Non-Collidable Roadside Infrastructure & Trees in Procedural Map)
- **Summary of Changes:**
  - Updated `ChunkBuilder` so all `HorrorKit_Infrastructure` (guardrails `Infra_Guardrail_Straight`/`Infra_Guardrail_Broken`, `Infra_Streetlamp`, `Infra_UtilityPole`, `Infra_RoadBollard_Glow`, `Infra_ChevronSign`, `Infra_PowerWire_20m`, plus any future assets in that kit) and all `HorrorKit_Props` (`Prop_DeadTree_A`, `Prop_DeadTree_B`, `Prop_DeadGrass_Cluster`, `Prop_Mailbox_Rusted`, `Prop_WoodFence_Segment`, `Prop_TrashDebris_Pile`, plus any future props) spawn with `CanCollide = false` and `CanQuery = false` (also prevents hold-`V` chase-cam and exit raycasts from snagging on poles/trees).
  - Kept driveable surfaces (`GrassGround`, `HorrorKit_Roads`) and buildings (`HorrorKit_Houses` + `DropoffPad`s) fully collidable (`CanCollide = true`, `CanQuery = true`).
  - Updated `MapService.archiveLegacyMap()` to also set `CanCollide = false` and `CanQuery = false` on the 9 loose hand-placed `Workspace.Tree` models that sit in/near the procedural road zone at runtime.
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.ChunkBuilder` (modified)
  - `ServerScriptService.Server.Services.MapService` (modified)
- **New Dependencies:** None.
- **Next Steps / Known Issues:** Verified in live Play mode across 36 active `ProceduralMap` chunks (`0` colliding roadside infrastructure, `0` colliding trees/props, `0` colliding loose `Workspace.Tree` parts; all roads, ground slabs, houses, and dropoff pads remain collidable; zero script errors). Studio returned cleanly to `Edit` mode.

## 2026-11-20  ERiplatki (via Antigravity) (Window Monster Forced Look, Camera Shake, Head-Banging, Growing Cracks & Lethal In-Van Breach)
- **Summary of Changes:**
  - **Forced Camera Look & Escalating Camera Shake (`WindowMonsterController`):**
    - Added `isLocalPlayerInsideVan()` detection covering seated cab occupants (`DriverSeat`, `FrontPassengerSeat`), rear cargo bench `PassengerSeat`s, and players standing anywhere inside the van hull.
    - While `WindowMonster3D` is active (`Threat` or `Attack`) for players inside the van, `RunService:BindToRenderStep("WindowMonsterCam", Camera.Value + 25)` smoothly locks camera look onto the monster's skull (`VanController:SetChaseCamBlocked(true)`) while layering continuous terror tremor + heavy impact rotational/positional shake on every head-bang and shatter.
    - Unlocks cleanly on repel (smooth blend back), van exit, death, or respawn (`CharacterAdded`), and removed `onStunChanged()`'s `hum.CameraOffset` override so `VanController`'s seated forward `CameraOffset` is never clobbered.
  - **Violent Head-Banging & 4-Stage Growing Spiderweb Cracks (`WindowMonster` & `WindowMonsterController`):**
    - Replaced idle tapping with synchronized `ClimbSeconds = 0.85` emergence followed by `BangCount = 5` violent skull windup-and-slam impacts over `ThreatSeconds = 9`, driving `WindowCrackL/R` (`0..4`) and `WindowBangSeq` from server `_tickThreat`.
    - Added pre-built 4-stage crisp spiderweb fracture overlays (`CracksLayer` on `WindowCoverL/R`'s `SurfaceGui` at `ZIndex = 2` behind `Shade` `ZIndex = 10` with `LightInfluence = 0.55` to eliminate Bloom washout), 7-piece glass chips popping on each impact, layered thud + crack spatial cues, and 4s delayed crack cleanup when repelled.
  - **Window Shatter, 3D Glass Shards & Lethal In-Van Rampage (`WindowMonster` & `WindowMonsterController`):**
    - On the 5th head-bang (`_fail()` / `WindowThreatEvent = "Attack"`), the server breaks `SideGlassL/R` (`WindowBrokenL/R = true`, `Transparency = 1`, `CanCollide = false`), the client bursts 26 tumbling 3D `GlassShard` parts inward (inheriting van velocity, zero collisions/van-physics load), and the monster vaults straight through the broken window into `DeliveryVan` local space—mauling the closest cab seat (`0.72s`), slashing the opposite cab seat (`1.15s`), bursting past the bulkhead to sprint down the cargo aisle (`1.50s E.45s`) with a final hull sweep at `2.35s` to kill everyone inside the van, and auto-repairing the broken window after `6.0s` so respawned players can continue the shift.
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.Monsters.WindowMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.WindowMonsterController` (modified)
- **Repository Files Modified:**
  - `LESSONS.md` (modified)
  - `DEVLOG.md` (modified)
- **New Dependencies:**
  - Replicated `DeliveryVan` attributes: `WindowCrackL`, `WindowCrackR`, `WindowBangSeq`, `WindowBrokenL`, `WindowBrokenR`, `WindowThreatClimb`, `WindowThreatBangCount`.
  - Optional custom SFX names supported in `ReplicatedStorage.Assets.Sounds`: `WindowMonsterBang`, `WindowMonsterCrack`, `WindowMonsterShatter`.
- **Next Steps / Known Issues:** Verified end-to-end in live Play mode: forced camera lock (`CamDot` up to `1.000`) in both cab & rear cargo bench, `WindowBangSeq` `0->4` and `Attack` shatter, visual `screen_capture` confirming razor-sharp Stage 3 spiderweb cracks over the monster's glowing skull with zero bloom washout, `26` flying 3D `GlassShard`s, monster pathing through cab (`X=3.3->-1.6`) and cargo (`Z=-1.1->+16.6`), lethal kills for both `DriverSeat` (`0.77s`) and rear cargo `PassengerSeat` (`1.67s`), `6.0s` glass auto-repair, and zero script console errors. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Focus:** `WindowMonster` Directional Pre-Arrival Audio/Visual Cues (Cargo Wall Denting) & Timed Forced-Look Release
- **Changes Made (in live Roblox Studio via MCP):**
  - `game.ServerStorage.Modules.Monsters.WindowMonster`:
    - Added synchronized `ApproachSeconds = 2.6` pre-arrival telegraph (`_startApproach`, `_clearApproach`, `_finishApproach`) replicating `WindowApproachSide`, `WindowApproachStart`, and `WindowApproachDuration` on `DeliveryVan` before the monster pops up at the cab glass.
    - Added early cover repel during the `Approach` phase (`_finishApproach` resolves directly to `WindowThreatEvent = "Repelled"` when the threatened side's window cover is already held shut).
    - Wired approach cleanup/transitions through `_trySpawn`, `ForceSpawn`, `ForceAttack`, `Update`, and `Reset`.
  - `game.StarterPlayer.StarterPlayerScripts.Client.Controllers.WindowMonsterController`:
    - Added 3D directional audio emitter `ApproachAudioAnchor_<Side>` racing strictly down the threatened side (`relX = -5.30` Left / `+5.30` Right, `relZ = 13.0 -> -7.5`) with EQ-filtered dull metallic thud (`t = 0`, `WindowMonsterApproachThud`) followed by 10 accelerating footsteps (`stepIdx 0..9`, `WindowMonsterFootstep` + `WindowMonsterStepThump`), synchronized with an exterior scrambling `Monster2_Window` at `relX = sx * 6.45`.
    - Added rear-cargo inward-bending wall dents (`WallDent`, `WallDentCore`, `WallDentCreaseT`, `WallDentCreaseB`, `DentDust` via `spawnWallDent`, `applyDentFrame`, `stepWallDents`) on `Interior.LinerL`, `Interior.LinerR_Front`, `Interior.LinerR_Rear`, and closed `SlidingDoor.DoorPanel` (`maxDepth = 0.72` / `0.84` heavy, `curDepth * 1.15` thickness anchored inside the inner face to guarantee zero exterior poke-through, skipping open `SlidingDoor`), updated in `chassis.CFrame` space on `RenderStepped`.
    - Updated `CAM_STEP_NAME` (`WindowMonsterCam`, `Camera.Value + 25`) with `INITIAL_LOOK_LOCK_DURATION = 0.95` (`threatLookStartedAt`, `forcedLookReleased`) so players inside the van are pulled to face the monster for the initial `0.95s` jump-pop and can freely look away afterward while camera shake continues, adding `CAM_PRE_STEP_NAME` (`WindowMonsterCamPre`, `Camera.Value - 5`) calling `stripAppliedShake()` before Roblox's `CameraModule` (`200`) to prevent camera aim drift.
- **Next Steps / Known Issues:** Verified in live Play mode: Left/Right spatial emitters (`AppAnchorX = -5.30` / `RightDents = 7`), cargo bay visual `screen_capture` confirming inward `WallDent` / `WallDentCore` / `WallDentCreaseT/B` geometry cleanly bounded on `Interior.LinerL` with zero z-fighting or exterior poke-through, early cover repel from `FrontPassengerSeat` (`WindowApproachSide = "R"` -> `Remotes.WindowCover:FireServer("R")` -> `WindowThreatEvent = "Repelled"`), initial `0.95s` forced look -> free look away in `DriverSeat` (`InitialLockDot = 1.000`, `PulledBackDuringLockDot = 1.000`, `FreeLookAwayFwdDot = 0.950`), and zero script console errors. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Focus:** Fix Broken Jump & Team Test Movement Lock (AvatarAbilities / ControlState Beta Bypass + `ClientBootstrap` Path)
- **Root Cause:** Even after switching `StarterPlayer.LuaCharacterController` from `Default` to `Legacy`, Roblox Studio's active experimental **AvatarAbilities / CCL** beta still injected `AbilityManagerActor`, `ControllerManager`, `ControlState`, and forced `Humanoid.EvaluateStateMachine = false` on spawned characters. Because `EvaluateStateMachine == false`, `PlayerModule`'s `AvatarAbilitiesInterface:isEnabled()` returned `true`, causing `ControlModule:characterMove` and `InputReplication.writeInputToCS` to ignore `JumpAction` (`Space`) in favor of `AbilityAction1` (stuck at `Enabled = false`, breaking jump: `dY = 0.00`, `JumpReq = false`) and route movement strictly through `ControlState` (which breaks on Team Test when clients/cloud server mismatch beta state). Additionally, `ClientBootstrap` waited on `StarterPlayer.StarterPlayerScripts.Client` instead of `script.Parent`.
- **Changes Made (in live Roblox Studio via MCP):**
  - `StarterPlayer.LuaCharacterController`: Set to `Enum.CharacterControlMode.Legacy`.
  - `StarterPlayer.StarterPlayerScripts.Client.ClientBootstrap`: Updated `clientFolder` lookup from `StarterPlayer:WaitForChild("StarterPlayerScripts"):WaitForChild("Client")` to `script.Parent :: Folder`.
  - `ServerScriptService.LegacyCharacterFix` (`Script`, created): Disables scripts inside `AbilityManagerActor`, strips `AbilityManagerActor`, `ControllerManager`, `ControlState`, `PlayerControlState`, and root sensors (`FloorSensor`, `LadderSensor`, `BuoyancySensor`), restores `HumanoidRootPart.CollisionGroup = "Default"` (from `CharacterRootParts`), and enforces `Humanoid.EvaluateStateMachine = true` plus `Enum.HumanoidStateType.Jumping` enabled across spawns and property changes—allowing `PlayerModule` to run its classic `Humanoid:Move` / `Humanoid.Jump` + `JumpAction` path cleanly.
  - `StarterPlayer.StarterPlayerScripts.LegacyCharacterClientFix` (`LocalScript`, created): Client-side companion disabling `AbilityManagerActor` client scripts (`ClientInitialize`) and keeping `Humanoid.EvaluateStateMachine = true` and `Jumping` enabled locally.
- **Repository Files Modified:** `DEVLOG.md`, `LESSONS.md`.
- **Next Steps / Known Issues:** Verified in live Play mode: Client & Server both report `EvalSM=true`, `AMA=nil`, `CM=nil`, `CS=nil`, `FloorS=nil`, `LadderS=nil`, `BuoyS=nil`, `HRP.CG=Default`, `JumpEnabled=true`; real keyboard Jump (`Space`) + Walk (`W`) measured `dY=7.31`, `dXZ=8.22`, `HumJumpState=true`, `JumpReq=true`; `DriverSeat` entry + `Space` exit restored `SeatPart=nil`, `Sit=false`, `CameraMode=Classic`, followed by post-exit jump (`dY=7.29`, `HumJumpState=true`) and unobstructed reverse walk (`dXZ=9.97`); server respawn (`LoadCharacter()`) preserved classic state with zero errors/warnings from any game or `PlayerModule` script. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create (`ClientBootstrap`, `LegacyCharacterFix`, `LegacyCharacterClientFix`) before starting a fresh **Team Test**, and teammates can also disable the experimental **Avatar Abilities** beta in **File ↁEBeta Features**.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Focus:** Van Tasks #1 & #2  EMonster-Blocked Cab Doors & Power Roll-Down Windows with Arm Animations
- **Changes Made (in live Roblox Studio via MCP):**
  - `Workspace.DeliveryVan.VanDrive`:
    - **#1 Monster-Blocked Doors:** Added `isDoorBlockedByMonster(side)` checking `WindowThreatSide == side` and a bounded `3.0s` breach window on `WindowThreatEvent == "Attack"` (using `WindowThreatEventTime`, listening to `WindowThreatSide`, `WindowThreatEvent`, and `WindowThreatEventSeq`). When active on a side, any open door on that side slams shut, `setOpen(true)` is blocked, the door handle `ProximityPrompt` shows `"Door jammed!"` with a `2.2°` rattle tween + `DoorJammedSfx` + `Notification` toast (`"Something is holding the door shut!"`), and `exitVanSeat` (`LeaveSeat`) refuses to open or eject out that side (`"Something is blocking that door! Switch seats [C] or shut the cover!"`).
    - **#2 Roll-Down Cab Windows:** Replaced static `WeldConstraint`s on `SideGlassL/R` (`owner[glass] = glass`) with movable `Weld`s (`WindowJointL`, `WindowJointR`; `ClosedC0`, `DownDirLocal`, `MaxTravel = 3.05`), added matching `WindowSwitchR` + `WindowSwitchLedR` on the right armrest (`CabDetail.Doors`), replicated neutral hand targets (`VanAnimWindowSwitchL`, `VanAnimDriverWindowSwitchR`, `VanAnimWindowSwitchR`), added `[R]` `WindowPromptL/R` armrest prompts + `VanControl("RollWindow", side)` (handled before the driver-only guard, `0.35s` debounce), `Heartbeat` window sliding + `WindowMotorSfx` (`action_falling.mp3` / optional `Assets.Sounds.WindowRollMotor`) + `syncGlassCollision`, replicated van/player attributes (`WindowRollL/R`, `WindowRollTargetL/R`, `VanWindowAnimSwitch`, `VanWindowAnimDir`, `VanWindowAnimSeq`), and automatic reset on `WindowBrokenL/R` repair.
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController`: Added `KEY_WINDOW` (`R`), `KEY_WINDOW_OTHER` (`T` for driver controlling right window), `VanController:ToggleWindow(side?)`, and updated the bottom-left controls panel to list `[R] Window`.
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController`: Added `winSwitch*/winTip*` switch targets and `Rig.winW/winSide/winDir`, animating subtle downward/upward press offsets (`-0.08` / `+0.06` studs with motor tremor) in `step(dt)` and blending `reachL`/`reachR` smoothly onto the active switch while keeping the opposite hand anchored on the wheel/lap (visible in first person and replicated to all players).
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.WindowMonsterController`: Added `getWindowFrameCF(glass, side)` reading `WindowJoint<side>.Part0.CFrame * ClosedC0` (lines 1351+, 1781, 1806) so the Window Monster always anchors cleanly to the window opening even when the side glass is rolled down.
- **Repository Files Modified:** `DEVLOG.md`, `LESSONS.md`.
- **Next Steps / Known Issues:** Verified in live Play mode after the final edit: Left window roll (`base=2.93 -> mid RollL=0.30, Sw=L, DistL=0.45, gripR=0.17 -> down RollL=1.00, relY=2.80 -> up RollL=0.00, relY=5.85`), rolled-down `windowmonster L` frame anchoring (`MonsterHeadRelY=5.76`), blocked door & `LeaveSeat` (`ActL="Door jammed!"`, `ActR="Open door"`, `SeatBlk=DriverSeat`, `DoorL=-0.7` mid-rattle, `"Something is blocking that door!"` toast, unjamming cleanly to `"Open door"` on clear), Passenger Right window roll (`base=2.48 -> mid RollR=0.36, Sw=R, DistR=0.35 -> down RollR=1.00, relY=2.80 -> up RollR=0.00`), plus prior visual `screen_capture` (`Van_RollDownWindow_FP`), `-68° -> 0°` open-door slam, `[R]` keybind test, and `SwitchSeat` -> Right exit. Zero script or audio errors in `LogService` / `get_console_output`. Studio returned to `Edit` mode; paused after #1 E2 awaiting user go-ahead for #3 E4. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Focus:** Van Tasks #3 & #4  ESlower Window Cover Pull-Up & Arm-Braced Seat-Switch Lift-and-Slide Animation
- **Changes Made (in live Roblox Studio via MCP):**
  - `ServerStorage.Modules.Monsters.WindowMonster`:
    - **#3 Slower Window Cover Pull-Up:** Added `CoverPullUpSeconds = 1.35` and `Raising: boolean` to `CoverState`. When `RequestCover` is invoked from `FrontPassengerSeat`, `WindowCover<Side> = true` replicates immediately so every client starts the slower `1.35s` roller-blind pull-up animation, while `c.Up = true`, active threat `self:_repel()`, and the `CoverHoldSeconds = 8` hold timer engage once the `1.35s` pull-up completes (and `_finishApproach` / `_trySpawn` respect `c.Up or c.Raising`).
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.WindowMonsterController`:
    - Replaced the instant `0.42s` blind tween with `BLIND_UP_TWEEN = TweenInfo.new(1.35, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut)` for pulling covers up and `BLIND_DOWN_TWEEN = TweenInfo.new(0.75, Enum.EasingStyle.Quad, Enum.EasingDirection.In)` when dropping.
  - `Workspace.DeliveryVan.VanDrive`:
    - **#4 Arm-Braced Seat-Switch Lift & Slide:** Added replicated seat-switch hand bracing attachments on `chassis` (`VanAnimConsoleBraceL`, `VanAnimConsoleBraceR`, `VanAnimSeatBraceL`, `VanAnimSeatBraceR`). Replaced the stand-up-and-teleport `SwitchSeat` handler with a `0.68s` smooth lift-and-slide across the center console (`SwitchSlideWeld`, `+0.62` stud vertical lift arc `math.sin(u * math.pi)`, `-7°` forward pitch, `±5°` lateral roll). By transferring `SeatWeld` to `SwitchSlideWeld` and setting `hum.Sit = false` at `t = 0` while pre-assigning `VanSeatRole`, Roblox's `~0.18s` post-unsit cooldown expires during the `0.68s` slide so `target:Sit(hum)` attaches `target.SeatWeld` (`VanShifted = true`) immediately on completion with zero stand-up or teleport.
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController`:
    - Updated `refreshSeatState` and `hookCharacter` (`VanSwitchActive` listener) so first-person van camera (`LockFirstPerson`) and HUD remain completely uninterrupted throughout `[C]` seat switches.
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController`:
    - Added `consoleBraceL/R`, `seatBraceL/R`, and dynamic `switchHandR/L` + `switchFootR/L` targets. While `VanSwitchActive == true`, both arms visibly plant and push down on the seat cushion and center console (`pushDip = -0.14 * sin(u*pi)`) to lift the player across to the steering wheel (when moving to Driver) or lap (when moving to Passenger), while feet step across the floorboard (`+0.38` stud step arc) and first-person limbs remain visible (`LocalTransparencyModifier = 0`).
- **Repository Files Modified:** `DEVLOG.md`, `LESSONS.md`.
- **Next Steps / Known Issues:** Verified in live Play mode: slower cover pull-up progression (`L_Cover: t=0.25:0.06 | t=0.70:0.52 | t=1.10:0.92 | t=1.50:1.00`; `CoverR_Repel: t=0.25:0.03 | t=0.70:0.41 | t=1.10:0.87 | t=1.48:1.00`), bidirectional `[C]` seat switch trajectories (`P2D`: `x = +2.21 -> +1.76 -> -0.51 -> -2.06 -> -2.21`, `y = 2.97 -> 3.15 -> 3.55 (+0.58 lift) -> 3.04 -> 2.97`, hands bracing at `rY=2.41..3.15, lY=2.52..2.98` before rising to wheel `3.66..3.76`, landing on `DriverSeat`; `D2P`: `x = -2.21 -> -1.97 -> +0.41 -> +1.30 -> +2.21`, `y = 2.97 -> 3.07 -> 3.56 (+0.59 lift) -> 3.35 -> 2.97`, hands dropping from wheel `3.60` to console brace `2.54..2.86` and settling on lap `2.35`, landing on `FrontPassengerSeat`, with `cam = LockFirstPerson` throughout). Zero game script errors. Studio returned to `Edit` mode; paused after #3 E4 awaiting user go-ahead for #5 E6. Remember to **Commit Drafts** in Team Create.


---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - Built 6 new low-poly dead tree variants in Blender (`DeadTree_01_Fork`, `DeadTree_02_Spire`, `DeadTree_03_Leaner`, `DeadTree_04_Twin`, `DeadTree_05_Snag`, `DeadTree_06_Crook`; ~152 E35 tris each) matching `Prop_DeadTree_A` / `Prop_DeadTree_B`, imported them into Roblox Studio, scaled 5.3ÁE(`24.1 E8.4` studs), matched their dark charcoal bark (`RGB(52, 54, 58)`, `Plastic`), anchored them beside the reference trees, and mirrored all 6 into `ReplicatedStorage.Assets.MapModels.HorrorKit_Props`.
  - Upgraded the procedural map forest (`MapService` + `ChunkBuilder`) to spawn all 8 dead tree variants across a 3-cell-deep (`300` stud) forest border (`ChunkBuilder.FOREST_BORDER_RADIUS = 3`, `MAX_SPAWNS_PER_TICK = 8`) that scales progressively denser and larger farther from the road: Ring 1 roadside `6 E` trees (`0.88× E.12×`, `CanCollide = false` within `95` studs of road center so the van never snags), Ring 2 mid-forest `14 E8` trees (`~1.15× E.55×`, solid blockers), and Ring 3 deep forest `22 E8` trees (`~1.50× E.00×`, up to ~97 studs tall, solid blockers) plus pooled invisible `ForestBoundary` walls along exposed Ring 3 outer edges to prevent running off the map.
  - Added `Assets/Props/DeadTrees.blend` and `Assets/Props/DeadTrees.glb` to the repo and documented the deep forest containment and planned far-from-van hunter monster in `GAME_DESIGN.md` (monster not implemented).
- **Studio Paths Modified/Created:**
  - `Workspace.MapModels.HorrorKit_Props.DeadTree_01_Fork` .. `DeadTree_06_Crook` (created)
  - `ReplicatedStorage.Assets.MapModels.HorrorKit_Props.DeadTree_01_Fork` .. `DeadTree_06_Crook` (created)
  - `ServerStorage.Modules.ChunkBuilder` (modified)
  - `ServerScriptService.Server.Services.MapService` (modified)
- **Repository Files Added/Modified:**
  - `Assets/Props/DeadTrees.blend`, `Assets/Props/DeadTrees.glb` (created)
  - `GAME_DESIGN.md`, `LESSONS.md`, `DEVLOG.md` (modified)
- **New Dependencies:** None (uses existing `ProceduralMap` pooling; adds internal pool key `__BoundaryWall` and `ChunkBuilder.FOREST_BORDER_RADIUS = 3`).
- **Next Steps / Known Issues:** Verified in live Play mode (`12` road chunks, `85` forest chunks, all 8 dead tree variants evenly distributed `141 E80` each, `Ring1` avg `7.2` trees/chunk @ `45.1` studs ↁE`Ring2` avg `15.1` @ `56.2` studs ↁE`Ring3` avg `21.5` @ `65.5` studs max `96.7`, `0` colliding roadside trees, `1,204` solid deep-forest trees, `25` `ForestBoundary` outer walls, zero script errors). Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create (`ChunkBuilder`, `MapService`) and grant the group experience permission to use the 6 personal-account mesh assets (`119484560624615`, `133992692268823`, `136479370207102`, `90019402294940`, `101456467687813`, `98035104750823`) in Creator Dashboard before publishing.

---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - Tuned procedural forest tree density and streaming performance to remove slight frame lag while keeping the full, imposing deep-forest look: trimmed per-chunk tree counts by ~25% (`Ring 1`: `5 E`, `Ring 2`: `10 E3`, `Ring 3`: `15 E9` with trunk spacing `18/15/12`), disabled `CastShadow` on distant `Ring 3` trees (explicitly reset on pool acquire in `ChunkBuilder`), and smoothed `MapService.MAX_SPAWNS_PER_TICK` from `8` ↁE`5`.
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.ChunkBuilder` (modified)
  - `ServerScriptService.Server.Services.MapService` (modified)
- **New Dependencies:** None.
- **Next Steps / Known Issues:** Verified in Play mode (`970` total active dead trees across `87` forest chunks  Edown ~25% from `1,295`; Ring 1 avg `5.9`, Ring 2 avg `10.9`, Ring 3 avg `14.8`; shadow casters cut from `1,295` to `542` with `428` far Ring 3 trees shadow-off; zero script errors). Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create (`ChunkBuilder`, `MapService`).

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Focus:** Hold-to-Pull-Up Window Covers & Fix Passenger-to-Driver Seat-Switch Camera Drop
- **Root Cause (Passenger -> Driver Camera Drop):**
  1. When an R6 avatar is already in a seated pose (with `Right Hip` and `Left Hip` rotated forward by `VanAnimController`), calling `target:Sit(hum)` computes `SeatWeld.C1 = CFrame.new(0, -0.76, 0) * CFrame.Angles(-math.pi/2, 0, 0)` from the bent-leg vertical extents instead of the canonical standing R6 `C1 = CFrame.new(0, -1.5, 0) * CFrame.Angles(-math.pi/2, 0, 0)`. Because `SwitchSeat` only restored `newSw.C0` without restoring `newSw.C1`, the driver's body and camera dropped down by `0.74` studs (`hrpY: 3.71 -> 2.97`, `camY: 5.41 -> 4.68`) upon landing in `DriverSeat`.
  2. Additionally, entering `DriverSeat` (`VehicleSeat`) caused Roblox's engine to switch `workspace.CurrentCamera.CameraSubject` from `Humanoid` to `DriverSeat`, ignoring `Humanoid.CameraOffset` (`CAB_FP_CAM_OFFSET`).
- **Changes Made (in live Roblox Studio via MCP):**
  - `Workspace.DeliveryVan.VanDrive`: Added `R6_SEAT_C1 = CFrame.new(0, -1.5, 0) * CFrame.Angles(-math.pi/2, 0, 0)` and `getCanonicalSeatC0(seat)`, enforcing both `C0` and `C1` in `bindCabSeatShift` and immediately on `newSw` after `target:Sit(hum)` in `SwitchSeat`.
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController`: Enforced `cam.CameraSubject = hum` and `hum.CameraOffset = CAB_FP_CAM_OFFSET` in `setFirstPersonLock(true)` and inside the first-person cab branch of `camConn` so switching into `DriverSeat` never switches `CameraSubject` to `VehicleSeat` or drops the camera.
  - `ServerStorage.Modules.Monsters.WindowMonster`, `ServerScriptService.Server.Services.MonsterService`, `ReplicatedStorage.Shared.NetDefs`, & `StarterPlayer.StarterPlayerScripts.Client.Controllers.WindowMonsterController`:
    - Converted window covers from a one-press toggle to a **hold-to-pull-up** mechanic (`NetController:FireServer("WindowCover", side, true/false)`, `NetDefs.WindowCover.MinInterval = 0.02`, `RateLimitPerSec = 16`).
    - Added `_tickCovers(dt)` in `WindowMonster.Update`: while holding `[Z]` / `[X]`, `c.Progress` advances at `1 / CoverPullUpSeconds` (`1.35s`) and the blind tweens linearly toward `1.0`. If the passenger releases the key before `c.Progress >= 1.0` (or leaves `FrontPassengerSeat`), `WindowCover<Side>` resets to `false` and the cover slides back down (`CoverDropSeconds = 0.75s`) without repelling. Once held all the way to `1.0`, `c.Up` latches to `true` for `CoverHoldSeconds = 8` and repels any threat on that side.
- **Repository Files Modified:** `DEVLOG.md`, `LESSONS.md`.
- **Next Steps / Known Issues:** Verified in live Play mode: early release at `0.55s` (`EarlyRelease_R: mid=0.38 -> dropped=0.00 (attr=false)`), full `1.48s` hold latch (`FullHoldLatch_L: top=1.00 -> afterRelease=1.00 (attr=true)`), and Passenger-to-Driver seat switch camera height (`P2D_CameraFix: beforeCamY=5.41 -> after(seat=DriverSeat,hrpY=3.71,headY=5.24,camY=5.42,subj=Humanoid,offY=0.05)`). Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - Modeled 8 new modular HorrorKit-matching road formations & variants in Blender (`Assets/Roads/NewRoads.blend`, built at `1 stud = 0.28 m` matching `Road_Straight`'s `60`-stud width, `100`-stud cell, `0.85` deck / `1.20` curb profile, and `R=20` corner fillets): `Road_CrossIntersection` (`100ÁE00`), `Road_Roundabout` (`100ÁE00`), `Road_CulDeSac` (`92ÁE00`), `Road_Bridge` (`61.1ÁE00`), `Road_PulloffBay` (`86ÁE00`), `Road_DamagedRough` (`60.7ÁE00`), `Road_SCurve` (`160ÁE00`, 2ÁE cells), and `Road_WideTurn90` (`180ÁE80`, 2ÁE cells).
  - Exported all 8 as single-primitive meshes sharing one embedded 512ÁE12 textured palette atlas (`Assets/Roads/NewRoads.glb`, `HorrorKit_RoadAtlas.png`), imported into Roblox Studio (`TextureID = rbxassetid://116369928377682`), scaled exact `1/0.28×` to exact stud sizes, set `CollisionFidelity = PreciseConvexDecomposition`, anchored, and lined them up beside the 4 existing roads in `Workspace.MapModels.HorrorKit_Roads`. Procedural map scripts were intentionally not modified yet.
- **Studio Paths Modified/Created:**
  - `Workspace.MapModels.HorrorKit_Roads.Road_CrossIntersection` (`rbxassetid://113709470661740`)
  - `Workspace.MapModels.HorrorKit_Roads.Road_Roundabout` (`rbxassetid://84769538109382`)
  - `Workspace.MapModels.HorrorKit_Roads.Road_CulDeSac` (`rbxassetid://78377713387098`)
  - `Workspace.MapModels.HorrorKit_Roads.Road_Bridge` (`rbxassetid://133376272696235`)
  - `Workspace.MapModels.HorrorKit_Roads.Road_PulloffBay` (`rbxassetid://125518970140506`)
  - `Workspace.MapModels.HorrorKit_Roads.Road_DamagedRough` (`rbxassetid://128238833357115`)
  - `Workspace.MapModels.HorrorKit_Roads.Road_SCurve` (`rbxassetid://71595213981898`)
  - `Workspace.MapModels.HorrorKit_Roads.Road_WideTurn90` (`rbxassetid://111725280710200`)
- **Repository Files Added/Modified:**
  - `Assets/Roads/NewRoads.blend`, `Assets/Roads/NewRoads.glb`, `Assets/Roads/HorrorKit_RoadAtlas.png` (created)
  - `LESSONS.md`, `DEVLOG.md` (modified)
- **New Dependencies:** Shared road atlas texture `rbxassetid://116369928377682` (plus the 8 MeshIds above; personal account `justhyne1205`  Egrant experience asset permissions in Creator Dashboard before publishing).
- **Next Steps / Known Issues:** Visually verified in Studio side-by-side with `Road_Straight` (`NewRoads_Overview`, `NewRoads_CloseComparison`). Ready to mirror into `ReplicatedStorage.Assets.MapModels.HorrorKit_Roads` and wire into `ProceduralRoadGraph` + `ChunkBuilder` when requested.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Focus:** Van Tasks #5 & #6  EDisable Touch-to-Sit (Prompt-Only Seat Sitting with Tuned Distances) & Hide Van Prompts During `[V]` Chase Cam
- **Changes Made (in live Roblox Studio via MCP):**
  - `Workspace.DeliveryVan.VanDrive`:
    - **#5 Disable Touch-to-Sit + Seat ProximityPrompts on All 9 Seats:** Disabled automatic touch-to-sit across all 9 van seats (`DriverSeat`, `FrontPassengerSeat`, and all 7 rear cargo `PassengerSeat`s) by setting `seat.CanTouch = false` and `seat.Disabled = (seat.Occupant == nil)`, only enabling a seat inside `sitInSeat(seat, hum)` at the moment a seat prompt or `[C]` `SwitchSeat` sits the humanoid (and keeping `Disabled = false` while occupied so `DriverSeat` reads driving inputs). Added raised `SeatPromptAttachment` (`Vector3.new(0, 0.85, 0)`) and `SeatPrompt` (`ProximityPrompt`) to all 9 seats (`CAB_SEAT_PROMPT_DISTANCE = 6.5` on `DriverSeat`/`FrontPassengerSeat`, `CARGO_SEAT_PROMPT_DISTANCE = 5.5` on the 7 rear cargo `PassengerSeat`s, enabled whenever unoccupied and unblocked) so prompts reliably appear when standing near/over a seat without conflicting with opposite walls or door handles.
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController`:
    - **#6 Hide Van Prompts While Holding `[V]` Perspective:** Imported `ProximityPromptService` and updated `updateChaseCamState`, `leaveVanCamera`, and the `camConn` `RenderStepped` loop to set `ProximityPromptService.Enabled = false` while holding `[V]` (`Chase Cam`) and restore `ProximityPromptService.Enabled = true` when returning to first person or exiting the van.
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode: all 9 seats verified with `SeatPrompt` enabled and touch-to-sit disabled (`Seats=9, PromptsEnabled=9/9, NoTouch=9/9, DisabledEmpty=9/9`), standing directly over a rear cargo `PassengerSeat` does NOT auto-sit (`StandOverAutoSat=false`, `RearPromptDist=1.10/5.5`, `DriverDoorwayDist=3.42/6.5`), sitting via prompt works cleanly and hides the prompt while occupied (`AfterPromptSit: sat=true, ppEnabled=false`), and holding `[V]` in the van sets `ProximityPromptService.Enabled = false` (`HoldingV: keyDown=true ppsEnabled=false camType=Scriptable`). Zero game script errors. Studio returned to `Edit` mode; paused after #5 E6 awaiting user go-ahead for #7 E8. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - Mirrored all 7 active new HorrorKit road models (`Road_CrossIntersection`, `Road_Roundabout`, `Road_Bridge`, `Road_PulloffBay`, `Road_DamagedRough`, `Road_SCurve`, `Road_WideTurn90`  Eexcluding `Road_CulDeSac`) into `ReplicatedStorage.Assets.MapModels.HorrorKit_Roads` (`PreciseConvexDecomposition` collision, object-pooled in `ChunkBuilder`).
  - Upgraded `ProceduralRoadGraph`, `ChunkBuilder`, and `MapService` to generate wider, longer multi-path looping road networks:
    - Detour loops now swing `2 E` cells (`200 E00` studs) sideways and rejoin `5 E` cells ahead using both single-side `Road_TIntersection` splits and dual-side 3-path splits via `Road_Roundabout` and `Road_CrossIntersection` (zero dead ends; 100% of paths loop back to the main road).
    - Added full 2ÁE multi-cell formation support (`WorldOffset`, `AnchorKey`, `MultiCellFiller` cells kept alive with their anchor in `MapService`) for sweeping `Road_SCurve` (`160ÁE00`) and `Road_WideTurn90` (`180ÁE80`) bends on both the main spine and wide detour corners.
    - Mixed `Road_Bridge`, `Road_PulloffBay` (with `BaySide`-aware infrastructure/forest avoidance), `Road_DamagedRough`, and `Road_Cracked` across straight segments, and added landmark lighting on `Road_Roundabout` and `Road_CrossIntersection`.
    - Kept 100% of delivery stop houses (`graph.Houses` + `DropoffPad`) strictly on straight main-spine cells while spawning optional decorative non-delivery `DecorHouse`s along side branches (with forest `avoidPoints` protection).
    - Extended `MapService` graph lookahead (`+22` steps, initial `28`) so 5 E cell detour splits finalize completely before chunks build.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Assets.MapModels.HorrorKit_Roads.Road_CrossIntersection` .. `Road_WideTurn90` (7 MeshParts mirrored)
  - `ServerStorage.Modules.ProceduralRoadGraph` (modified)
  - `ServerStorage.Modules.ChunkBuilder` (modified)
  - `ServerScriptService.Server.Services.MapService` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:** None (uses existing `ProceduralMap` object pooling and road templates in `ReplicatedStorage.Assets.MapModels.HorrorKit_Roads`).
- **Next Steps / Known Issues:** Verified live in Play mode across 5 seeds ÁE100 steps (all 7 active new road pieces spawning: `20` Roundabouts, `22` CrossIntersections, `38` TIntersections, `45` WideTurn90, `35` SCurves, `93` Bridges, `101` PulloffBays, `122` DamagedRough, `38` decorative branch houses; `0` CulDeSacs, `0` dead ends, `0/149` branch delivery violations) and visually verified both `Road_SCurve` (`ProcMap_SCurveAndBridge`) and a live 3-path `Road_Roundabout` ↁE`Road_CrossIntersection` dual loop (`ProcMap_3PathLoopOverview`) with pixel-perfect road seams, clear pull-off bays/bridges, dense dead forest, and zero console errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create (`ProceduralRoadGraph`, `ChunkBuilder`, `MapService`).

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Focus:** Rear Cargo Passenger Seat `[C]` Switching to Looked-At / Mouse-Targeted Seat with Arm-Braced Bench Scoot Animation
- **Changes Made (in live Roblox Studio via MCP):**
  - `Workspace.DeliveryVan.VanDrive`:
    - Tagged all 7 rear cargo `PassengerSeat`s with `VanSeat = true` and `VanRearSeat = true`, wired `bindCabSeatShift(seat)` (using seat-local `Vector3.new(0, 0, -CAB_SEAT_SHIFT)` in `getCanonicalSeatC0(seat)` so both `-Z`-facing cab seats and `+X`-facing rear bench seats shift along their own forward `LookVector`), and replicated `VanSeatRole = "RearPassenger"` when occupied.
    - Updated `SwitchSeat` (`switchRemote.OnServerEvent:Connect(function(player, requestedTarget))`) to accept a target rear cargo `PassengerSeat`, computing distance-scaled duration (`0.56s..1.05s`) and multi-hop lift arcs (`hops = 1..3`, `hopSin = math.abs(math.sin(u * math.pi * hops))`, `liftY = 0.60 * hopSin`) across `SwitchSlideWeld` and replicating `VanSwitchFromLocal`, `VanSwitchToLocal`, and `VanSwitchHops`.
    - Updated `exitVanSeat` (`LeaveSeat`) so pressing `Space` in a rear cargo `PassengerSeat` steps the player `+1.85` studs inward into the interior cargo aisle (`relX ≁E-1.9`).
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController`:
    - Added `"RearPassenger"` to `SeatedRole` and implemented `findTargetSeatForSwitch(seat)` using both mouse-ray (`cam:ViewportPointToRay`) and camera-look raycast + cone alignment (`dot >= 0.78` or `perpDist <= 1.75` with `dot >= 0.40`) so pressing `[C]` in a rear cargo seat switches specifically to the unoccupied seat the player is looking at / pointing their mouse at (never a random seat).
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController`:
    - Added seated lap/floor limb posing (`sCF * CFrame.new(±0.60, 0.45, -1.10)` / `sCF * CFrame.new(±0.50, -1.35, -1.65)`) and first-person limb unveiling for `RearPassenger` seats, plus multi-hop rear-bench seat-switch arm bracing (`curWorld ± benchRight * 0.70 + upVec * 0.36 + inwardVec * 0.55 + pushDip`) and floorboard foot stepping (`stepArcR/L`).
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode: seated at rear cargo seat `z = -2.61`, aimed camera at `z = 5.65` (skipping 2 intermediate seats), pressed `[C]` -> landed directly on `seatRelZ = 5.65, hrp = (-3.62, 3.71, 5.65), role = RearPassenger`; then switched from `z = 5.65` to `z = 12.54` (`f0(z=5.65,y=3.71) -> f2(z=7.62,y=4.29,rY=3.07,lY=3.22) -> f4(z=11.67,y=4.10,rY=2.98,lY=2.73) -> f6(z=12.54,y=3.71,seatZ=12.54)`). Zero script console errors. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Focus:** Van Tasks #7 & #8  ECustom Circular ProximityPrompt UI + Accurate Handle/Switch/Seat Placements & 5 New Driver Interior Control Animations
- **Changes Made (in live Roblox Studio via MCP):**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.PromptUIController` (created) & `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`:
    - **#7 Custom Circular Proximity Prompt UI:** Created `PromptUIController` converting every `ProximityPrompt` in `Workspace` (and on `Workspace.DescendantAdded`) to `Enum.ProximityPromptStyle.Custom` and rendering a compact circular `BillboardGui` (`CircularPrompt_<Name>`) with a dark inner circle (`35ÁE5 px`), centered keybind label (`E`, `F`, `R`, etc.), dual-arc `360°` `UIGradient` outer progress ring (`RightHalfClip` / `LeftHalfClip`) that fills smoothly during holds and flashes on trigger, and a compact action pill underneath (`ActionLabel`).
  - `Workspace.DeliveryVan.VanDrive`:
    - **#7 Accurate Prompt Attachments & Tight Distances:** Updated `prompt()` to parent prompts to centered `PromptAttachment`s on `Cab.DoorHandleL/R`, `SlidingDoor.DoorHandle`, and `RearDoors.RearHandleL/R` (`MaxActivationDistance = 5.5`), parented `WindowPromptL/R` to `SwitchPromptAttachment` on `CabDetail.Doors.WindowSwitch0` and `WindowSwitchR` on the door armrests (`MaxActivationDistance = 4.2`), and positioned `SeatPromptAttachment` right over the cushion center (`Vector3.new(0, 0.35, -0.15)`) on all 9 seats (`CAB_SEAT_PROMPT_DISTANCE = 5.5`, `CARGO_SEAT_PROMPT_DISTANCE = 4.8`).
    - **#8 Replicated Interior Control Targets & Pose Relay:** Created server-replicated attachments on the existing 3D interior parts inside `CabDetail`: `VanAnimHornPad` (on `Wheel.HubBody` at `Wheel.HornPad`), `VanAnimStalkL` (on `Wheel.StalkLTip` behind left side of wheel), `VanAnimShiftKnob` (on `Console.ShiftKnob`), `VanAnimHandbrake` (on `Console.HandbrakeGrip`), and `VanAnimDashBtn` (on `Dash.HazardBtn`). Extended `"Pose"` and `flushPose` to replicate `PoseDrift` and `PoseHandbrake` attributes on `DeliveryVan`.
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController`:
    - **#8 Driver Hand & Control Animations (FP + Replicated):**
      - **Honking (`[H]` / `HornOn`):** Right hand (`reachR`) leaves the 3-o'clock rim and presses into `VanAnimHornTip` at the center of the steering wheel (`(-2.09, 3.56, -8.66)`).
      - **Headlights (`[L]` / `HeadlightsOn`):** Left hand (`reachL`) reaches behind the left side of the wheel to flick `VanAnimStalkTip` (`(-3.10, 3.43, -8.81)`).
      - **Cab Light (`[K]` / `CabLightOn`):** Right hand (`reachR`) reaches forward to press `VanAnimDashTip` on the center dashboard (`(-0.61, 3.20, -8.61)`).
      - **Drifting (`[LeftShift]` / `PoseDrift`):** Right hand (`reachR`) grips `VanAnimShiftTip` (`Console.ShiftKnob`) and actively works the joystick with live steering and oscillation.
      - **Handbrake (`[B]` / `PoseHandbrake`):** Right hand (`reachR`) dynamically pulls and alternates between `VanAnimHandbrake` (`Console.HandbrakeGrip`) and `VanAnimShiftKnob` (`Console.ShiftKnob`).
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode: all 22 workspace `ProximityPrompt`s converted to `Custom` (`Prompts=22, Custom=22, VanAttachmentPrompts=16`), live circular prompt UI verified on `Cab.DoorHandleL.PromptAttachment` (`CircularPrompt_ProximityPrompt(key=E, act=Open door, ring=true)`), and driver hand animations verified (`Base: R(-1.55,3.61,-8.85) L(-2.87,3.61,-8.85)` -> `Horn[H]: R(-2.09,3.56,-8.66) dR=0.59` -> `Headlights[L]: L(-3.10,3.43,-8.81) dL=0.30` -> `CabLight[K]: R(-0.61,3.20,-8.61) dR=1.05`). Zero script console errors. Studio returned to `Edit` mode. All 8 van tasks (#1 E8) are now complete! Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Focus:** Replace Bottom-Left Driver Controls GUI with In-Car Circular ProximityPrompts on Cab Controls
- **Changes Made (in live Roblox Studio via MCP):**
  - `Workspace.DeliveryVan.VanDrive`:
    - Created in-car `DriverControl` `ProximityPrompt`s (`Style = Enum.ProximityPromptStyle.Custom`, `VanPromptRole = "DriverControl"`, `MaxActivationDistance = 4.6`, enabled only when `driverSeat.Occupant ~= nil`) mounted directly on the 3D interior controls inside `CabDetail`:
      - `HornPrompt` (`[H] Honk`) on `CabDetail.Wheel.HubBody.VanAnimHornPad`
      - `HeadlightsPrompt` (`[L] Headlights: ON/OFF`) on `CabDetail.Wheel.StalkLTip` behind the left side of the wheel
      - `CabLightPrompt` (`[K] Cab light: ON/OFF`) on `CabDetail.Dash.HazardBtn` on the center dashboard
      - `DriftPrompt` (`[SHFT] Drift`) on `CabDetail.Console.ShiftKnob`
      - `HandbrakePrompt` (`[B] Handbrake`) on `CabDetail.Console.HandbrakeGrip`
      - `BoostPrompt` (`[Q] Boost`) on `CabDetail.Wheel.SpokeBtn`
    - Also gated `WindowPromptL/R` `.Enabled` by cab seat occupancy (`refreshWindowPrompts`) so window switch prompts only enable when a cab seat is occupied.
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.PromptUIController`:
    - Added `isPromptAllowedForLocalPlayer` role filtering so `DriverControl` prompts are visible only to the seated driver and `WindowSwitch` prompts are visible only to the corresponding cab seat occupant, plus live golden ring highlight while holding a driver control key (`H`, `LeftShift`, `B`, `Q`).
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController`:
    - Disabled the bottom-left `VanControlsHint` text panel (`controlsPanel.Visible = false`) in favor of the in-car circular prompts on the physical cab controls.
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode: `BottomLeftGUI=false | VisibleCircularDriverPrompts(6)=CircularPrompt_BoostPrompt[Q:Boost] | CircularPrompt_CabLightPrompt[K:Cab light: OFF] | CircularPrompt_DriftPrompt[SHFT:Drift] | CircularPrompt_HandbrakePrompt[B:Handbrake] | CircularPrompt_HeadlightsPrompt[L:Headlights: ON] | CircularPrompt_HornPrompt[H:Honk]` (plus `CircularPrompt_WindowPromptL[R:Roll down window]` on the door armrest). Zero script console errors. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.




---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - Replaced the teleport-back-to-`(0,0)` shift reset with **endless forward Factory Depot progression** across `ProceduralRoadGraph`, `ChunkBuilder`, `MapService`, `ChuteService`, `ShiftService`, and `ShiftController`:
    - **Roadside Factory Depot Reservation & Relocation (`ProceduralRoadGraph.ReserveDepotAhead` + `MapService.ReserveAndRelocateDepot`):** When a shift ends (triggered **both** on completing all deliveries AND on the timer hitting `00:00`), reserves a clear `4ÁE` roadside lot `~6 E` cells ahead on a straight main-spine cell (clearing overlapping forest chunks and blocking future forest trees/guardrails/poles from the driveway), relocates the existing `Workspace.Factory` (`150` parts), `Workspace.StartArea` (`3,070` parts: chute, shops, decor), `Workspace.SpawnLocation`, and `Workspace.StartAreaGround` via a single `workspace:BulkMoveTo` call (zero 3,220-part cloning bloat), lays a flush `DepotDrivewayApron` across the curb, refreshes `ChuteService:RefreshBindings()`, and places a glowing green `DepotBeaconAnchor` + billboard inside the bay.
    - **Invisible Wall + Subtle Physical Barricade (`MapService:SetShiftGateActive`):** Spawns `Workspace.ShiftGateBarrier` (`ShiftGateWall` `130ÁE6ÁE` invisible collision wall + 2 weathered steel/wood sawhorse barricades with slow-blinking amber warning beacons + 4 worn traffic cones) across the road just past the factory driveway exit (also active during initial Shift #1 Prep) so players can pull in and restock freely but cannot proceed until the next shift starts.
    - **All-Alive-Players Ready-Up Button (`ShiftService` + `ShiftController`):** Replaced the old `Return to Depot` teleport button and `Z < 135` auto-start with a compact `StartNextShiftBtn` HUD button during `Prep` (`ShiftAction = "ToggleReady"`, requiring every currently alive player `Humanoid.Health > 0` to ready up, displaying `0/N` / `Ready ✁E(R/N)  ECancel`, and automatically re-evaluating on `Humanoid.Died`, `CharacterAdded`, and `PlayerRemoving`). Once all alive players are ready, the gate drops and the next shift's delivery stops generate further ahead on the continuing road.
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.ProceduralRoadGraph` (modified)
  - `ServerStorage.Modules.ChunkBuilder` (modified)
  - `ServerScriptService.Server.Services.MapService` (modified)
  - `ServerScriptService.Server.Services.ChuteService` (modified)
  - `ServerScriptService.Server.Services.ShiftService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:**
  - `ShiftAction` action: `"ToggleReady"` (replaces `"ReturnToWarehouse"` teleport; `"StartShift"` aliases to ready toggle).
  - `ShiftState` snapshot fields added: `TimedOut`, `GateActive`, `ReadyCount`, `AliveCount`, `ReadyUserIds`.
  - Runtime workspace instances: `Workspace.ShiftGateBarrier`, `Workspace.DepotBeaconAnchor`, `Workspace.ProceduralMap.DepotDrivewayApron`.
- **Next Steps / Known Issues:** Verified end-to-end live in Play mode: Shift #1 initial Prep gate + `Start Shift #1 (0/1)` click dropped barrier cleanly; completed Stop #1 (`$100`) and let timer expire naturally at `00:00` ↁEconfirmed zero teleport back to `(0,0)`, Factory + StartArea + SpawnLocation + ChuteMouth relocated cleanly onto West roadside lot at `(460.9, -1109.6)` with `0` overlapping trees, `ShiftGateBarrier` (`39` parts, `wallCollide = true`) spawned past the driveway, visually verified via `RelocatedDepot_StreetView` and `RelocatedDepot_AerialView`, drove van into relocated bay ↁEbeacon cleared, `6` prompts intact inside relocated `StartArea`, `Start Next Shift (0/1)` appeared, clicking ready dropped `ShiftGateBarrier` and launched `SHIFT #2 (0/4 stops)` seamlessly down the continuing road with zero console errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create (`ProceduralRoadGraph`, `ChunkBuilder`, `MapService`, `ChuteService`, `ShiftService`, `ShiftController`).

---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - Sealed out-of-bounds player escapes at the starting factory (`MapService`): widened `ShiftGateWall` to `180` studs, added `StartAreaBoundary` with tall invisible wing-wall seals (`StartBayWingSeal_L` / `StartBayWingSeal_R` spanning `Z = 136..180`, `36` studs tall) closing the 4-stud side gaps between `Bay_WingWall_L/R` and `ShiftGateWall`, plus tall South/West/East invisible perimeter walls around the expanded `680ÁE40` `StartAreaGround`.
  - Added `StartAreaForest` (`~215` dead trees across all 8 variants + dead grass clusters, growing denser and taller farther out, with zero trees inside the factory footprint) wrapping the left, right, and rear behind the starting factory; cleanly destroyed on Shift #2+ factory relocation (replaced by a right-sized `DepotGroundPad` cleanly behind the roadside anchor so grass never Z-fights across the road).
- **Studio Paths Modified/Created:**
  - `ServerScriptService.Server.Services.MapService` (modified)
- **Repository Files Modified:** `DEVLOG.md`.
- **New Dependencies:** Runtime workspace folders `Workspace.StartAreaForest`, `Workspace.StartAreaBoundary`, and `Workspace.ProceduralMap.DepotGroundPad`.
- **Next Steps / Known Issues:** Verified in Play mode: collision probes confirmed all 3 escape vectors blocked (`gapTest_EastPastWingL = StartBayWingSeal_L`, `gapTest_WestPastWingR = StartBayWingSeal_R`, `gapTest_NorthPastGate = ShiftGateWall`), `0` trees inside factory, visually verified full wrap-around dead forest behind and beside the factory (`StartFactory_ForestFullWrap`), zero console errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create (`MapService`).

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - Built **Monster #2  EThe Road Chase Monster** using the tall, antlered deer-skull **Skinwalker model (`Monster6_Skinwalker`)**:
    - **Articulated 3D Skinwalker Model (`ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker`):** Constructed a 135-part, 15-bone articulated Skinwalker rig (`ProceduralSkinwalkerRig = true`, `HipHeight = 4.5`) with a bleached deer skull, asymmetrical branching antlers (`13` beam/tine segments), hollow eye sockets with glowing neon eyes + `PointLight`, hinged needle-toothed lower mandible (`Jaw`), tattered dark pelt shroud over an exposed ribcage & dorsal spine (`Torso`), overly long clawed arms (`UpperArmL/R`, `ForearmL/R`, `HandL/R`), and digitigrade cloven-hooved legs (`UpperLegL/R`, `LowerLegL/R`, `FootL/R`).
    - **Server Chase Tug-of-War State Machine (`ServerStorage.Modules.Monsters.ChaseMonster` + `MonsterService`):**
      - Spawns `115` studs behind the van's rear bumper (`Spawning` ↁE`Chasing` ↁE`Ramming` / `Evaded`) and syncs replicated attributes on `Workspace.DeliveryVan` (`ChaseActive`, `ChaseState`, `ChaseDistance`, `ChaseLateral`, `ChaseSpeed`, `ChaseStartTime`, `ChaseEvent`, `ChaseEventTime`, `ChaseEventSeq`, `ChaseRamCount`).
      - Compares the van's signed forward velocity against the Skinwalker's sprint speed (`BaseChaseSpeed = 74` studs/s + shift scaling; van cruising top speed is `95` studs/s and Boost `[Q]` is `140` studs/s): closes in when the van slows down, stops, crashes, or is stunned, and falls back when the driver maintains high speed or boosts until evaded at `175` studs.
      - Includes **Horn Flinch Counterplay (`[H]`)** once per chase within `48` studs (`ChaseEvent = "HornFlinch"`, slowing the Skinwalker and pushing it back `+9` studs), on-foot road slash hazard for players caught outside the van, and a **Rear-Bumper Ram Climax (`ChaseDistance <= 2.5`)** that physically jolts the van chassis, deducts `10s` from the shift clock, briefly stuns the van, and pops open the rear cargo doors (`VanDrive` listener on `ChaseEvent == "Ram"`).
    - **Client 60 FPS Digitigrade Gallop Animator & Audio (`ChaseMonsterController` + `ControllerList`):**
      - Drives a 60 FPS 15-bone procedural sprint/gallop cycle behind the van via `workspace:BulkMoveTo` with downward road-surface raycasting so cloven hooves track ground height, forward-reaching talons as `ChaseDistance` drops under `40` studs, 3D spatial hoofbeat thuds + antler clicks + deer-skull bellows, rear-proximity tension vignette & HUD pursuit meter, and zero-drift camera tremor (while leaving `[V]` Chase Cam completely unrestricted so players can look back at the pursuing Skinwalker).
    - **Admin Testing Command (`chasemonster` / `cm` / `skinwalker`):** Added `ServerScriptService.Cmdr.Commands.chasemonster` and `chasemonsterServer` (`spawn`, `close`, `ram`, `evade`, `clear`).
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker` (created)
  - `ServerStorage.Modules.Monsters.ChaseMonster` (created)
  - `ServerScriptService.Server.Services.MonsterService` (modified)
  - `ServerScriptService.Cmdr.Commands.chasemonster` (created)
  - `ServerScriptService.Cmdr.Commands.chasemonsterServer` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
  - `Workspace.DeliveryVan.VanDrive` (modified  Erear cargo doors pop open on `ChaseEvent == "Ram"`)
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode (`d0=80.0(Spawning) -> d1=70.1(Chasing) -> d2=46.9(Chasing)`, `ClientModel=SkinwalkerChaser3D (Parts=135)`, `RamReply=Forced Skinwalker Chase Monster rear-bumper ram attack. | Event=Ram | RamCount=1 | RearDoorPrompt='Close rear doors'`, `EvadeEvent=Evaded`). Zero console errors. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - Overhauled the Road Chase Monster into a **Colossal Broken-Legged Skinwalker Crawler** larger than the delivery van (`~26.9 ÁE23.6 ÁE22.6` studs):
    - **Colossal Broken-Legged Rig with Wrapping Fingers (`ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker`):** Rebuilt `Monster6_Skinwalker` as a 168-part, 17-bone articulated crawler (`ColossalCrawlerRig = true`, `HipHeight = 3.4`, `UpperArmLength = 11.5`, `ForearmLength = 12.5`) featuring a massive bleached deer skull & towering branching antlers, unhinging toothed `Jaw` exposing a glowing crimson `GulletCavern` / `GulletCoreGlow` throat cavity, huge 24-stud IK arms, articulated `FingersL`/`FingersR` bone groups (4 two-segment clawed fingers per hand that splay while reaching and curl around props/van), and fractured trailing hind legs (`UpperLegL/R`, `LowerLegL/R`, `FootL/R`).
    - **Forest Emergence & Woods Tree-Toppling Intro (`ChaseMonster` + `ChaseMonsterController`):** Spawns inside the roadside woods (`ChaseSpawnSide = "L" | "R"`, `ForestSpawnLateral = 42`) with a `2.3s` emergence phase (`ChaseState = "Spawning"`), unleashing an echoing forest roar + camera tremor and parting/toppling nearby trees crashing toward the highway (`triggerForestEmergence`, `ToppledTreesCount = 6` verified).
    - **2-Bone Analytical Arm IK, Environment Prop Grabbing & Ragdoll Dragging Legs (`ChaseMonsterController`):**
      - Scans nearby `ProceduralMap`, `StartAreaForest`, `StartArea`, and `Factory` parts ahead of each shoulder for **Houses/Buildings, Lamp Posts/Poles, Trees, and Guardrails** (with road-curb fallback), solves 2-bone analytical IK (`solveTwoBoneArmIK`) to plant the hand onto the surface, curls `FingersL`/`FingersR` around the target, and tilts/strains grabbed trees, poles, and guardrails as it hauls itself forward (`haulSurge` speed pulses in `ChaseMonster`).
      - Simulates `UpperLegL/R -> LowerLegL/R -> FootL/R` with a 60 FPS Verlet/pendulum ragdoll solver (`stepRagdollLeg`, `LegDragVerified = true`) clamped to road raycast elevation so both broken legs drag, fishtail, and bounce across the asphalt.
    - **"Grab the Van & Shove It Down Its Throat" Catch Climax (`ChaseMonster` + `ChaseMonsterController` + `chasemonster`):** On catch (`ChaseDistance <= 4.5` or `cm ram` / `cm devour`), both giant IK hands clamp onto the sides/roof of `DeliveryVan` (`GrabKindL = "Van"`, `GrabKindR = "Van"`, `-88°` finger curl), `Jaw` unhinges `-82°` to expose its throat, rear cargo doors fly open, and the van is yanked backward/upward before wrenching free (with `cm devour` alias added in `ServerScriptService.Cmdr.Commands.chasemonster` / `chasemonsterServer`).
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker` (rebuilt)
  - `ServerStorage.Modules.Monsters.ChaseMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (modified)
  - `ServerScriptService.Cmdr.Commands.chasemonster` (modified)
  - `ServerScriptService.Cmdr.Commands.chasemonsterServer` (modified)
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode via Cmdr (`chasemonster spawn 75`, `chasemonster devour`, `chasemonster clear`): confirmed forest spawn lateral ease (`41.97 -> 31.19`), `ToppledTrees=6`, 168-part colossal rig (`26.9 ÁE23.6 ÁE22.6` studs), environment prop IK tracking (`GrabL/GrabR`) & ragdoll leg dragging (`LegDrag=true`), devour climax (`State=Ramming`, `GrabL=Van`, `GrabR=Van`, `JawRelPitch=-82.0 deg`, `FingerRelCurl=-88.0 deg`, `RearAction='Close rear doors'`), and clean despawn/prop restore after `clear`. Zero script console errors. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - Scaled the Colossal Skinwalker Chase Monster up ~2.5ÁElarger (`46.5 ÁE44.0 ÁE127.4` template extents; `66.3 ÁE52.6 ÁE92.4` live posed extents) so it visibly dwarfs `DeliveryVan`, reaches deep into the treeline to grab trees/poles/houses, and physically lifts and shoves the van into its open throat instead of merely bumping the rear bumper:
    - **True Colossal Rig (`ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker`):** Rebuilt with 172 descendants (`HipHeight = 8.2`, `UpperArmLength = 28.0`, `ForearmLength = 30.0`, `UpperLegLength = 15.0`, `LowerLegLength = 14.5`, `FootLength = 11.5`), a `14.5`-stud-wide deer skull with `44+`-stud branching antlers, a `13.5 ÁE12.5 ÁE14.0` `GulletCavern` throat cavity lined with `ThroatRibRing` arches, `8.8`-stud articulated `FingersL`/`FingersR` talons, and massive broken hind legs.
    - **Van-Grab & Throat-Devour Physics (`ChaseMonster` + `VanDrive` + `VanController`):**
      - Replaced the rear-bumper ram with a `2.4s` **Van Grab & Throat-Shove** sequence (`GrabDistance = 16.0`, pulling `ChaseDistance` from `12.0` down to `-5.5` studs inside the open throat).
      - Added `BoostTriggeredAt` tracking on `BoostPrompt.Triggered` (`VanDrive`) and cooperative `ChaseState == "Ramming"` lifting/backward-pulling in `VanController` (`vel = -look * 18 + Vector3.new(0, 7.5, 0)`) while leaving Boost (`[Q]`) unblocked by `VanStunned` during the grab so the driver can blast free early with `[Q]` Boost or `[H]` Horn; otherwise the crunch deals `35` damage and hurls the van free before rebounding to `68` studs.
    - **Colossal 58-Stud Arm IK & Emergence Scaling (`ChaseMonsterController`):** Expanded `triggerForestEmergence` (`110`-stud radius, up to `8` trees toppled/parted), `findEnvironmentAnchor` (`68`-stud scan ahead, `56.5`-stud IK reach, `18`-stud grab height, stronger `42° E8°` tree/pole bending), `-86°` jaw unhinge during devouring, and `-92°` claw wrap around the van roof/sides (`GrabKindL/R = "Van"`).
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker` (rebuilt at colossal scale)
  - `ServerStorage.Modules.Monsters.ChaseMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified)
  - `Workspace.DeliveryVan.VanDrive` (modified)
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode (`chasemonster spawn 90`, `chasemonster devour`, `chasemonster clear`): `Ext=66.3x52.6x92.4`, `Toppled=8`, `Grabs=House(BinBack),LampPost(LiftPost)`, `LegDrag=true`, `State=Ramming Dist=12.0->5.6`, `VanLift_dY=4.43`, `FwdDelta=-14.91`, `JawPitch=-86.0`, `FingerCurl=-92.0`, `Hands=Van/Van`, and zero script console errors. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - Made the Colossal Skinwalker Chase Monster **much faster** and implemented full **Eat-the-Van** swallowing physics (`ChaseMonster`, `VanController`, `ChaseMonsterController`):
    - **High-Speed Pursuit (`ChaseMonster` + `ChaseMonsterController`):** Raised `BaseChaseSpeed = 104` studs/s (`MaxBaseChaseSpeed = 122`, `CatchupBonusMax = 16`, `StoppedClosingCap = 82`, `SpawnIntroSeconds = 1.25`), forcing active `[Q]` Boost / `[H]` Horn counterplay, and doubled the client IK crawl cadence (`crawlFreq = 2.4..4.4` cycles/s, fast reach phase `u < 0.30`).
    - **Full Eat-the-Van Sequence (`ChaseMonster` + `VanController`):**
      - During `ChaseState == "Ramming"`, the server temporarily takes physics ownership of `DeliveryVan` (`AlignPosition` + `AlignOrientation`, zero anchored parts) while `VanController` zeroes wheel motor torque and yields velocity overrides (`beingDevoured`) without blocking `[Q]` Boost break-free.
      - **`"Grabbing"` (`0.0s..1.0s`):** Lifts the van high up in front of the colossal open jaws (`LiftY ~ +18` studs) with a `0.25s..1.0s` Boost `[Q]` / Horn `[H]` break-free window during natural chases (`cm devour` forces full swallow).
      - **`"Swallowing"` (`1.0s..2.7s`):** Pitches the van nose-up (`+28°..+52°`) and shoves it rear-first through the teeth straight into `GulletCavern` (`ChaseDistance = 8.0 -> -10.0`).
      - **`"Swallowed"` (`2.7s..4.5s`):** Snaps the jaw shut (`JawPitch = -6°`), hides the swallowed van (`VanSwallowed = true` -> `LocalTransparencyModifier = 1` on `DeliveryVan`), deducts `25s`, kills players inside/near the van (`hum.Health = 0`), triggers `SwallowBlackout`, clutches/wipes around the bulging throat (`GrabKind = "Throat"`), and cleanly restores the van upright on the road upon departing (`_cleanupDevourConstraints`).
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.Monsters.ChaseMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (modified)
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode: speed test closed `78.2` studs in `0.95s` (`101.5 -> 23.3`, `ChaseSpeed = 82.0`); full swallow curve verified across all 3 phases (`On_Grabbing: LiftY=18.02, JawPitch=-86.0`, `On_Swallowing: NoseY=0.45, AnchorZ=-28.1`, `On_Swallowed: VanSwallowed=true, VanLTM=1.0, JawPitch=-6.0, HandL=Throat, Dist=-10.0, AnchorZ=-8.5`), and clean constraint/visibility reset after `clear` (`AfterSw=false, AfterLTM=0.0, AfterAP=false`). Zero script console errors. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.



---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - **Expanded Procedural Road Generator with 6 Advanced 100%-Looping Macro Formations (`ProceduralRoadGraph`):**
    - Replaced the single repetitive rectangular bypass loop with a balanced, non-repeating library of 6 distinct macro formations using only existing `HorrorKit_Roads` (zero dead ends; `Road_CulDeSac` never spawned) and existing `HorrorKit_Houses` (`House_A_Cabin`, `House_B_Suburban`, `House_C_Ranch`) strictly as non-delivery decorative houses (`DecorHouse`) along side branches:
      1. `DeepForestWing` ("Out-and-Back Sweep"): `4 E` cells (`400 E00` studs) deep into the dense woods around sweeping `Road_WideTurn90` bends with decorative cabins on outer & horizontal legs.
      2. `StaggeredZSplit`: asymmetrical dual-side branches where one side splits early (`gz0..gz0+5`) and the opposite side splits 3 cells later (`gz0+3..gz0+8`).
      3. `CrossroadsVillage`: compact `5ÁE` ghost-town neighborhood with alternating `Road_Roundabout` / `Road_CrossIntersection` hubs, parallel side streets, 3 cross-alleys, and `4 E` decorative abandoned houses.
      4. `LongBackroadBailouts`: `9`-cell-long forest backroad (`300` studs out) with sweeping `Road_WideTurn90` ends, cabins, and a mid-way `Road_Bridge` bailout lane back to the main road.
      5. `DoubleRoundaboutFigure8`: two asymmetric dual-loop `Road_Roundabout` / `Road_CrossIntersection` lobes separated by a center `Road_Bridge` straight stretch with alternating wide (`3`-cell) and tight (`2`-cell) sweeping outer arcs.
      6. `SCurveChicaneSplit`: curvy outer route chaining `Road_WideTurn90` + `Road_SCurve` + `Road_WideTurn90` paired against a shorter `Road_DamagedRough` / `Road_Cracked` inner spine road.
    - Widened lateral branch bounds (`BRANCH_MIN_GX = -11`, `BRANCH_MAX_GX = 11`), kept 100% of actual delivery stops (`graph.Houses` + `DropoffPad`) strictly on straight main-spine cells, extended house-eval buffer (`#SpineOrder - 13`) and `ReserveDepotAhead` lookahead (`+32`), and prevented `_straightRun` from counting `Turn90` or reusing prior formation cells.
  - **Decorative Yard Accents & Gentle Forest Tree Trim (`ChunkBuilder`, `MapService`):**
    - Added optional non-collidable `Prop_Mailbox_Rusted` and `Prop_WoodFence_Segment` yard accents to `DecorHouse` lots in `ChunkBuilder.BuildRoadChunk` (no `DropoffPad` or `StopHouseId`).
    - Gently reduced forest tree counts by a couple trees per chunk (~18 E0% lighter for smoother FPS while keeping the woods thick and ominous): Ring 1 `4 E` (`minTrunkSpacing = 19`), Ring 2 `8 E1` (`16`), Ring 3 `12 E6` (`13`), and trimmed `MapService.StartAreaForest` from `215` ↁE`175` trees. Kept progressive height scaling, solid deep-forest collision (`>= 95` studs), Ring 3 `CastShadow = false`, and outer `ForestBoundary` walls intact.
    - Extended `MapService` streaming window (`SPAWN_RADIUS = 850`, `DESPAWN_RADIUS = 950`, lookahead `currentSpine + 28`, initial `ExtendToStep(34)`).
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.ProceduralRoadGraph` (modified)
  - `ServerStorage.Modules.ChunkBuilder` (modified)
  - `ServerScriptService.Server.Services.MapService` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:**
  - Verified with a 10-seed ÁE120-step graph audit: all 6 formations spawned evenly (`DeepForestWing=15`, `StaggeredZSplit=11`, `CrossroadsVillage=17`, `LongBackroadBailouts=11`, `DoubleRoundaboutFigure8=14`, `SCurveChicaneSplit=15`), `0` dead ends, `0` CulDeSacs, `0` branch delivery violations, `0` seam/mask mismatches, `373` main-spine delivery houses, `202` decorative branch houses, and `10/10` `ReserveDepotAhead` passes.
  - Verified live in Play mode with aerial `screen_capture`s of both `CrossroadsVillage` and `LongBackroadBailouts` (`StartAreaForest = 175` trees, `ProceduralMap` avg `8.6 E.7` trees/chunk, zero console errors). Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - Upgraded the Colossal Skinwalker Chase Monster with **88-stud long-reach arms**, **much faster real pursuit speed**, deliberate **forward torso pull-lunges**, and a **full 3D destruction wake** (`Monster6_Skinwalker`, `ChaseMonster`, `ChaseMonsterController`):
    - **88-Stud Reach IK Arms & Claws (`ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker`):** Rebuilt arms to `UpperArmLength = 42.0`, `ForearmLength = 46.0` (`172` descendants; `46.5 ÁE44.0 ÁE162.1` template extents; `108.1 ÁE63.7 ÁE100.4` live posed extents) with thickened `GiantPalm` (`6.0 ÁE2.2 ÁE7.8`), `ThumbTalon` (`8.5`), and `12`-stud articulated wrapping talons (`FingersL`/`FingersR`).
    - **Faster Pursuit & Lunge Velocity (`ServerStorage.Modules.Monsters.ChaseMonster`):** Increased `SpawnDistance = 160`, `EvadeDistance = 240`, `ForestSpawnLateral = 72`, `BaseChaseSpeed = 124` studs/s (`MaxBaseChaseSpeed = 142`, `CatchupBonusMax = 24`, `StoppedClosingCap = 105`, `SpawnIntroSeconds = 1.15`, `HornFlinchSlow = 46`, `HornFlinchPushback = 18`), with stronger haul lunge pulses (`haulSurge = 0.62..1.38`).
    - **Long-Reach Prop IK, Forward Pull-Lunge & 3D Destruction Engine (`ChaseMonsterController`):**
      - Updated `ARM_L1 = 42.0`, `ARM_L2 = 46.0`, `crawlFreq = 1.15..1.85` Hz, `20`-stud high reach arcs (`u < 0.34`), `10.5`-stud forward torso lunge surges on each pull, and `92`-stud prop scanning (`86`-stud max IK reach, `58`-stud road fallback).
      - Built 60 FPS `BulkMoveTo` client debris (`MAX_DEBRIS = 90` with gravity & spin) and fading 3D destruction scars (`MAX_SCARS = 36`) across houses (`HouseBreachHole`, `BrokenClawGash`, `3.5°` jolt, flying planks/masonry), trees (flat snap + bark splinters), lamp posts/poles (`80° E8°` snap + Neon spark streaks + flash light), guardrails (`68° E4°` tear + metal shards), and road surfaces (`RoadCrater`, `UpturnedAsphaltSlab`, continuous `22`-stud wake scarring & `0.18s` wake destruction sweep), all cleaned up cleanly on `clear` / despawn.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker` (rebuilt with 88-stud arms)
  - `ServerStorage.Modules.Monsters.ChaseMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (modified)
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode (`Ext = 108.1 ÁE63.7 ÁE100.4`, `Toppled = 8`, `Grabs = House(Window_East_Upper_03), Road(RoadCurb)`, `Scars = 5 (24 parts)`, `Debris = 90`, `Props = 5` -> clean `Scars = 0`, `Debris = 0` on `clear`, and active `"Chasing"` closing speed verified at `135.8 -> 37.3` = `98.5` closed in `1.01s` / `97.5` studs/s rate, `maxSpd = 105.0`). Zero script console errors. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - **Cleaned Up Baked Static Clutter on `TrackerScreen` (`Workspace.DeliveryVan.CabInterior.TrackerScreen.SurfaceGui.Screen.Radar`):**
    - Removed the 10 fake baked-in decorative clutter instances (`6` fake static green dots, `2` fake static red dots, fake `"UNK SIGNAL"` label, and frozen `42°` green diagonal line) while preserving the radar rings, crosshairs, compass ticks, `N / E / S / W` labels (renamed to `CompassN/E/S/W`), and `DashController`'s rotating `Sweep`.
  - **Upgraded In-Van GPS Radar to Real-Time Heading-Up Mode (`ShiftController` & `ShiftService`):**
    - Switched radar math in `ShiftController` to **Heading-Up** orientation updated smoothly every frame on `RenderStepped` (zero per-frame allocations): projects target offsets into the van's horizontal `(Forward, Right)` frame (`Forward = up`, `Right = right`), keeps a crisp pure-Frame cyan-white upward GPS chevron (`VanArrow`) centered at `0°` (avoiding missing Unicode font glyphs on `SurfaceGui`), and orbits `CompassN/E/S/W` smoothly around the radar rim as the van turns.
    - **Active Shift  ENext Delivery House:** Renders the current active delivery stop as a bright pulsing **green dot** (`RGB 65, 255, 115`) with a crisp mint-white stroke and pulsing `TargetPing` ring (clamped cleanly to the outer rim when beyond `RADAR_RANGE = 900` studs).
    - **Active Shift  ERemaining Stops:** Added `RemainingStops` to `ShiftService`'s `ShiftState` snapshot (plus automatic re-broadcast when a streamed `DropoffPad` refines `PadWorldPos`) and rendered remaining uncompleted stops as smaller, dimmer green dots (`RemainingDot_1..N`) so drivers/navigators can read upcoming stops at a glance.
    - **Return Phase  ENext Factory Depot:** Renders the relocated Next Factory Depot as a distinct pulsing **gold dot** (`RGB 255, 205, 55`) with matching gold ping ring while hiding remaining stop dots.
    - **Prep Phase:** Cleanly hides all target dots and ping rings until the shift begins.
- **Studio Paths Modified/Created:**
  - `Workspace.DeliveryVan.CabInterior.TrackerScreen.SurfaceGui.Screen.Radar` (modified  Eremoved 10 fake static clutter elements, named `CompassN/E/S/W`)
  - `ServerScriptService.Server.Services.ShiftService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:**
  - `ShiftState` snapshot field: `RemainingStops` (`{ { HouseId: number, Address: string, Pos: Vector3 } }`).
- **Next Steps / Known Issues:**
  - Verified live in Play mode across `Prep` (`TargetDotVis=false`, `RemVis=0`, `CompassE` at top while parked facing East), `Active` at East/North/West headings (confirmed accurate Heading-Up dot projection & rotating `N/E/S/W`, bright green active dot + 2 smaller dimmer remaining stop dots + crisp pure-Frame cyan-white van chevron via in-cab `screen_capture`), and `Return` (confirmed pulsing gold `NEXT FACTORY DEPOT` dot with `RemVis=0` via in-cab `screen_capture`). Zero console errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - **Fixed Van Seats Prematurely Kicking Players Out Across All 9 Seats (`VanDrive`, `VanController`, `AntiExploitService`):**
    - **Root Cause:** Keeping empty seats at `seat.Disabled = true` and toggling `seat.Disabled = false` on the exact same frame as `seat:Sit(hum)` triggered a Roblox client/server replication & ownership race that broke `SeatWeld`, causing `Occupant` listeners to immediately slam `seat.Disabled = true` and eject players. Additionally, `DeliveryVan.ModelStreamingMode` defaulted to `Default` under `Workspace.StreamingEnabled = true`, and `VanController:LeaveSeat()` lacked a post-sit grace window and `VanSwitchActive` guard.
    - **`Workspace.DeliveryVan.VanDrive`:** Registered non-collidable `"VanSeat"` `CollisionGroup`, added `configurePromptOnlySeat(seat)` keeping `seat.Disabled = false` permanently while disabling touch-to-sit via `CanTouch = false`, `CanCollide = false`, and stripping any `TouchTransmitter`; cleared `hum.PlatformStand` in `sitInSeat`; added `exitToken` + `switchingPlayers` guard in `exitVanSeat`; enforced `DeliveryVan.ModelStreamingMode = Enum.ModelStreamingMode.Persistent` (`Edit` + runtime).
    - **`StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController`:** Added `seatedAt` tracking and a `0.35s` post-sit grace window + `VanSwitchActive` guard in `LeaveSeat()`.
    - **`ServerScriptService.Server.Services.AntiExploitService`:** Exempted `VanSwitchActive == true` from speed-cap flags during `[C]` seat switches.
  - **Made Colossal Skinwalker Chase Monster Much Faster so Players Must Use Boost `[Q]` (`ChaseMonster`, `VanController`, `ChaseMonsterController`):**
    - **`ServerStorage.Modules.Monsters.ChaseMonster`:** Raised `BaseChaseSpeed = 134` studs/s (`MaxBaseChaseSpeed = 148`, `ShiftSpeedStep = 3.0`, `CatchupBonusMax = 32` easing smoothly above `vanForwardSpeed > 105`, `CloseMercySlow = 0`, `StoppedClosingCap = 155`, `SpawnIntroSeconds = 0.85`, `SpawnDistance = 155`, `EvadeDistance = 225`) and tightened `haulSurge = 0.88..1.12x` so its sprint speed never dips below the van's `MAX_SPEED = 95`.
    - **`VanController` & `ChaseMonsterController`:** Upgraded Boost `[Q]` to `BOOST_SPEED = 158`, `BOOST_PUSH = 58`, `BOOST_DRAIN = 24` (`~4.17s` tank while keeping `MAX_SPEED = 95`), and updated client crawl cadence (`crawlFreq = 1.35..2.40` Hz, `pullSurgeZ = 12.5`).
- **Studio Paths Modified/Created:**
  - `Workspace.DeliveryVan` (`ModelStreamingMode = Enum.ModelStreamingMode.Persistent`)
  - `Workspace.DeliveryVan.VanDrive` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified)
  - `ServerScriptService.Server.Services.AntiExploitService` (modified)
  - `ServerStorage.Modules.Monsters.ChaseMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (modified)
- **Repository Files Modified:** `DEVLOG.md`, `LESSONS.md`.
- **Next Steps / Known Issues:** Verified end-to-end in live Play mode: all 9 seats confirmed `Disabled=false, CanTouch=false, CanCollide=false, CollisionGroup="VanSeat", TouchTransmitter=nil, StreamingMode=Persistent` with walk-over anti-touch (`WalkOverSeatPart=nil` on cab & rear seats), zero kicks across `DriverSeat` (`1.0s` idle + `1.56s` moving + `12s` Server/Client trace), `[C]` `SwitchSeat` (`DriverSeat -> FrontPassengerSeat`), moving rear `PassengerSeat` (`95` studs/s, `0.8s`, `kicks=0`), and intentional `LeaveSeat`; chase speed verified parked (`135.3 E55.0` studs/s), `95` studs/s cruising (`140.7 E70.2` studs/s closing `123.0 -> 95.6`), and `158` studs/s Boost (`128.0 E40.9` studs/s pulling away `135.0 -> 150.5` with `seat=DriverSeat`). Zero script console errors. Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - **Reduced `WindowMonster` Spawn Frequency (`ServerStorage.Modules.Monsters.WindowMonster`):**
    - Increased `Config.FirstThreatDelay` (`18` -> `45`s), `AfterThreatDelayMin` (`14` -> `38`s), and `AfterThreatDelayExtra` (`14` -> `27`s), making Shift 1 spawns occur every `38 E5s` (up from `14 E8s`).
    - Updated `_scheduleNext()` cooldown scaling (`shrink = math.min(12, (shiftNumber - 1) * 3)`) with a higher minimum cooldown floor (`26`s vs `8`s, giving `26 E3s` by Shift 5+).
    - Paused the spawn countdown in `Update()` whenever `DeliveryVan:GetAttribute("ChaseActive") == true` so the Window Monster never overlaps an active Road Chase Monster pursuit.
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.Monsters.WindowMonster` (modified)
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode (`Config: First=45 Min=38 Extra=27 | Shift1=[38.06..64.95] | Shift5=[26.11..52.94] | PauseTest: init=45.0 duringChase=45.0 afterChase=40.0`) with zero game script console errors; Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.



---

## 2026-11-20  ERiplatki (via Claude)
- **Focus:** Van seat-switch bugs: (1) van jumps when switching seats with `[C]`, (2) camera snaps forward when switching to the driver seat.
- **Changes Made (in live Roblox Studio via MCP):**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified): added a `VanSwitchLookKeep` render step (`Camera.Value + 1`). While the `[C]` slide runs (`VanSwitchActive == true` and `hum.SeatPart == nil`) it stores the camera look direction in chassis space, then re-applies it for `0.4s` after landing. **Camera snap root cause:** Roblox's `VehicleCamera` forces the view to yaw `0` / pitch `-18` whenever the avatar becomes seated in a `VehicleSeat` (`DriverSeat`); `FrontPassengerSeat` is a plain `Seat` so only passenger -> driver snapped. **Verified in Play mode** (yaw kept within about 0.5 degrees at +50 / -70 in both directions, e.g. `-70 -> -70.4`, `50 -> 49.6`).
  - `Workspace.DeliveryVan.VanDrive` (modified): in the `SwitchSeat` handler, all character parts are put in the `VanSeat` collision group and set `Massless = true` for the duration of the slide, restored `0.2s` after landing. **This did NOT fix the jump** (see below). It is harmless but unproven, so remove it if it turns out to be useless.
- **Van jump: root cause NOT found yet.** Server-side sampling of `DeliveryVan.PrimaryPart` during a parked switch showed the van lifting about `1.4` studs (peak `vy` roughly `6-8` studs/s, `av` up to about `0.7`) within the first ~0.6s of the slide, in BOTH directions (driver -> passenger and passenger -> driver). The player owns the van's network ownership (`GetNetworkOwner() == player`). The same size of jump happened before and after the collision-group/massless change, so character-limb depenetration and character mass are ruled out. Remaining suspects, not yet tested: (a) `hum.Sit = false` + `sw:Destroy()` at slide start letting the Humanoid state machine apply a jump/getting-up velocity to the welded `HumanoidRootPart` (which moves the whole van assembly), (b) `startDriveSession` / `stopDriveSession` in `VanController` on seat change (`restore()`, motor torque, drive loop velocity writes), (c) network ownership handoff. Suggested next test: while seated, keep the `SeatWeld` alive and slide with `SeatWeld.C0` instead of unseating, or `hum:ChangeState(Enum.HumanoidStateType.Physics)` during the slide, and A/B each against the same sampler.
- **Studio Paths Modified/Created:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified)
  - `Workspace.DeliveryVan.VanDrive` (modified)
- **New Dependencies:** None (reuses existing `VanSeat` collision group and `VanSwitchActive` player attribute).
- **Next Steps / Known Issues:** Van jump on `[C]` still open (see above). The Studio MCP connection dropped at the end of the session, so confirm both scripts above saved in Studio (the `VanController` edit was applied and tested in Play; the `VanDrive` edit was applied in Edit mode). Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - **Big, Chaotic, Ultra-Long-Reach Movement & Near-Miss Swipes (`StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController`):**
    - **Velocity-Lead Ultra-Long Forward Arm Scanner (`findEnvironmentAnchor`):** Added shoulder forward velocity prediction (`leadDist = math.clamp(worldSpeed * reachDuration, 18, 56)`), forward-biased corner/roof clamping (`reachAimPos = predictedShoulder + forwardDir * 24`), `28 E7` stud forward reach filtering scored heavily toward farthest forward distance (`fwdProj * 1.65`), and a `78`-stud forward road curb fallback so both `88`-stud arms always reach aggressively out in front even at `134 E70+` studs/s pursuit speed.
    - **Desperate "Just Barely Missing" Van-Swipe Lunges (`isSwipeLunge`):** Within `96` studs during `"Chasing"`, alternating arms execute a wide haymaker windup (`u < 0.26`, `±42 E6` studs lateral), blast across the rear bumper `3.5 E.0` studs behind the van (`0.26 <= u < 0.72`, `sx * 38 -> -sx * 16` lateral sweep at full up to `87`-stud extension with wind-whoosh SFX and snapped claw curl), and overshoot-crash into buildings/trees/poles/asphalt (`u >= 0.72`) with heavy thuds, camera shake, and stumble recoil.
    - **Chaotic Stumbling Torso, Head & Building Impacts:** Slowed sweep cadence to weighty readable arcs (`crawlFreq = math.clamp(effectiveSpeed * 0.010, 1.05, 1.55)` Hz) paired with `16.5 E5.5` stud forward pull lunges, multi-harmonic lateral staggering (`chaosLat`), damped spring stumble physics (`stumbleLat`, `stumbleRoll`, `stumblePitch`), violent shoulder-twisting torso yaw (`±28°`) / roll (`±22°`) / pitch (`-16°±11°`), widened `42`-stud house/wake crash radius, `6.5°` house structural jolts + extra plank/brick debris, and clean rip-loose release when blasting past planted anchors (`relAnchorFwd < -16`).
- **Studio Paths Modified/Created:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (modified)
- **Repository Files Modified:** `DEVLOG.md`.
- **Next Steps / Known Issues:** Verified in live Play mode (`chasemonster close 85` & `close 48` while driving at `95` studs/s): `MaxForwardReach = 97.8` & `95.7` studs ahead of `Root` (`fwdL=78.1`, `fwdR=89.2`), `SwipeMissCount = 1` (`L=SwipeMiss` alternating with `R=Tree`/`Guardrail`/`LampPost`), `BuildingStumbles = 2`, `DestroyedPropsCount = 9`, `seat=DriverSeat` held solidly throughout, and zero game script console errors; Studio returned cleanly to `Edit` mode (`6807141d-6567-4853-a980-bec7b2f2d9ee`). Remember to **Commit Drafts** in Team Create.


---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - **Creeping Trailing Fog & Fallen-Tree Debris Barrier (`MapService`):**
    - Tracked farthest forward spine progress (`maxReachedSpine`) and added a creeping `Workspace.BackFogBarrier` positioned `4` spine cells behind `maxReachedSpine` (activates once `maxReachedSpine >= 6`, always ahead of `DESPAWN_SPINE_BACK = 6` so players never see bare/despawned grass or void behind them).
    - Built `BackFogBarrier` from a tall invisible collision wall (`BackFogWall`, dynamically widened across parallel multi-path road formations so nobody can detour around it), 4 layered vertical-gradient dark-teal fog curtains (`SurfaceGui` + `UIGradient` dissolving cleanly to `1.0` transparent at the top with zero hard rectangular edge against the night sky), billowing dark `DarkFogMist` + `GroundMist` `ParticleEmitter`s, 5 fallen/sprawled dead trees (`HorrorKit_Props`), and mangled broken guardrails / wood fence splinters / trash heaps / tilted chevron signs (`HorrorKit_Infrastructure` / `HorrorKit_Props`). Kept purely diegetic with zero radar/HUD bump warnings.
    - Protected all chunks between `backBarrierSpine - 2` and the van from despawning, raised `MAX_SPAWNS_PER_TICK` (`5` ↁE`8`, boosted to `14` while reversing), exposed `MapService:GetBackBarrierSpine()` / `GetMaxReachedSpine()`, and destroyed leftover `Workspace.StartAreaGround` in `ReserveAndRelocateDepot()` so no empty grass field remains behind after Shift #1.
  - **"No Turning Back" Missed Delivery Handling (`ShiftService` & `ShiftController`):**
    - Stored `SpineIndex` and `Missed` on each `StopRecord` and checked `MapService:GetBackBarrierSpine()` during `Phase == "Active"`: when the trailing fog wall advances past an active delivery house, that stop is automatically marked **MISSED** (forfeits its `$100` payout and shift on-time bonus while keeping completed stops paid), broadcasts `"MISSED STOP: <Address>  Eswallowed by the fog!"`, clears its beacon/prompt, and immediately advances `activeStopIndex` to the next stop (or triggers `Return` / Next Factory Depot approach if it was the final stop) so a shift can never soft-lock.
    - Excluded `Missed` stops from `RemainingStops` so the in-van `TrackerScreen` radar immediately removes missed stops and locks onto the next stop (or gold depot dot).
- **Studio Paths Modified/Created:**
  - `ServerScriptService.Server.Services.MapService` (modified)
  - `ServerScriptService.Server.Services.ShiftService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:**
  - Runtime Model: `Workspace.BackFogBarrier` (`BackFogWall`, `BackFogSheet_1..4`, `BackFogEmitterBar`, fallen dead trees & roadblock debris).
  - `MapService` API: `MapService:GetBackBarrierSpine()`, `MapService:GetMaxReachedSpine()`.
  - `ShiftState` stop field: `Missed` (boolean).
- **Next Steps / Known Issues:**
  - Verified live in Play mode: `BackFogBarrier` stayed `nil` at start, spawned cleanly ~4 cells behind the van (`Parts=18`, `Emitters=2`, `FallenTrees=5`, `Debris=7`, dynamically widened `WallSize=(710, 44, 8)` across a multi-path formation), automatically marked overshot stops MISSED and advanced cleanly (`583 OLD MILL RD` ↁE`984 OLD MILL RD` ↁE`Return` `NEXT FACTORY DEPOT` with gold radar dot & `RemDots=0`), destroyed `Workspace.StartAreaGround` (`nil`) on depot relocation, visually verified the gradient-faded dark fog + fallen trees/debris via road-level `screen_capture` (zero hard sky edge, zero bare grass), and confirmed zero console errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - **Replaced Random Road Chase Timer with Condition-Only Spawning (`ShiftService`, `MonsterService`, `ChaseMonster`):**
    - **`ServerScriptService.Server.Services.ShiftService` & `MonsterService`:** Added `ShiftService:GetMonsterContext()` exposing live `Phase`, `TimeRemaining`, `CompletedStops`, `TotalStops`, `TimedOut`, `MissedAnyStop`, and `IncompleteShiftEnd`, and passed `ctx` into `MonsterService`'s `m:Update(dt, active, shiftNumber, ctx)` loop.
    - **`ServerStorage.Modules.Monsters.ChaseMonster`:** Removed `FirstChaseDelay` / `AfterChaseDelayMin` / `AfterChaseDelayExtra` random spawns and replaced them with 3 strict natural triggers (plus `ChaseSpawnReason` attribute + `PostChaseCooldown = 18s` breather; pauses while `WindowThreatSide`/`WindowApproachSide` is active; resets delivery delay & stillness on each completed delivery):
      1. **Standing Still Too Long (`"StandingStill"`):** Triggers after `StillTriggerSeconds = 22`s below `StillSpeedThreshold = 10` studs/s (warning at `15s`; drains `3.5×` while driving `>= 18` studs/s).
      2. **Taking Too Long (`"TakingTooLong"` / `"LowTime"`):** Triggers after `StopDelayTriggerSeconds = 70`s without completing a delivery (warning at `55s`), or once per shift when `TimeRemaining <= 35`s (`LowTimeTriggerSeconds`) with packages still undelivered.
      3. **Incomplete Shift End (`"IncompleteShift"`):** Triggers immediately upon entering `"Return"` when `TimedOut`, `MissedAnyStop`, or `CompletedStops < TotalStops` to hunt the van toward the Next Factory Depot, resetting cleanly upon reaching `"Prep"`  Ewhile clean on-time completed shifts never spawn the Chaser on the depot drive.
- **Studio Paths Modified/Created:**
  - `ServerScriptService.Server.Services.ShiftService` (modified)
  - `ServerScriptService.Server.Services.MonsterService` (modified)
  - `ServerStorage.Modules.Monsters.ChaseMonster` (modified)
- **Repository Files Modified:** `DEVLOG.md`, `GAME_DESIGN.md`.
- **New Dependencies:** `ShiftService:GetMonsterContext()`; replicated `DeliveryVan` attribute `ChaseSpawnReason`.
- **Next Steps / Known Issues:** Verified all 7 scenarios in live Play mode (`1_FastDrivingNoSpawn(act=false)`, `2_Still22s(act=true,reason=StandingStill)`, `3_TooLong70s(act=true,reason=TakingTooLong)`, `4_LowTime(act=true,reason=LowTime)`, `5_IncompleteReturn(act=true,reason=IncompleteShift)->7_DepotPrep(act=false)`, `6_CleanCompleteReturn(act=false)`, `LiveVan_ChaseSpawnReason=""`), zero game script console errors, Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - **Rebalanced Chase Monster Speed Just Below Full Van Speed (`ChaseMonster`, `ChaseMonsterController`):**
    - **`ServerStorage.Modules.Monsters.ChaseMonster`:** Re-tuned pursuit speeds against `VanController`'s `MAX_SPEED = 95` and `BOOST_SPEED = 158` so the Skinwalker closes in whenever the van stops, corners, or cruises under top speed, while steadily losing ground when the player holds full speed (`95` studs/s) or hits Boost `[Q]`:
      - Set `Config.BaseChaseSpeed = 88`, `ShiftSpeedStep = 1.0`, `MaxBaseChaseSpeed = 93`, `CatchupBonusMax = 14`, `StoppedClosingCap = 95`, `SpawnDistance = 125`, and `EvadeDistance = 195`.
      - Updated the `Chasing` rubberband in `ChaseMonster:Update` so `distBonus` (beyond `80` studs) eases smoothly to `0` across `vanForwardSpeed = 78..92` (`fullSpeedEase`), and tuned `haulSurge` to `0.90 + 0.20 * (math.sin(self._elapsed * 5.2) ^ 2)` (mean `1.0×`).
    - **`StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController`:** Updated client fallback `chaseSpeed` to `88` and tuned `crawlFreq` to `math.clamp(effectiveSpeed * 0.012, 1.05, 1.50)` so the sweeping hand-over-hand cadence remains weighty at the new pursuit speed.
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.Monsters.ChaseMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (modified)
- **Repository Files Modified:** `DEVLOG.md`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** Verified in Play mode across `Shift 1`, `Shift 5`, and `Shift 6`: from `110.00` studs on `Shift 1`, stopped (`0`, `1s`) closed to `22.31` (`-87.69`), `75` studs/s (`5s`) closed to `37.33` (`-72.67`), `84` studs/s (`5s`) closed to `79.00` (`-31.00`), full speed `95` studs/s (`5s`) opened to `144.67` (`+34.67`), and Boost `158` studs/s from `SpawnDistance = 125.00` hit `Evaded` at `196.27` within `2s`. On late shifts, `Shift 5` cornering at `84` studs/s (`5s`) closed to `62.81` (`-47.19`), while holding full speed `95` studs/s still pulled ahead (`Shift 5`: `124.65`, `+14.65`; `Shift 6`: `119.65`, `+9.65`). Zero game script console errors; Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.


---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - **Fixed Sidepath Bypass Around Factory `ShiftGateBarrier` (`MapService` & `ProceduralRoadGraph`):**
    - Widened `ShiftGateWall` from `180` studs to full map-corridor width (`2048 ÁE48 ÁE8` studs, Roblox's max single-part span covering `±1024` studs across all lanes, sidepaths, and forest margins) so neither the van nor players on foot can ever bypass the shift gate before clicking **"Start Next Shift"**.
    - Added automatic matching sawhorse barricades & traffic cones across any parallel branch road cell intersecting the gate's `Z` plane, and updated `ProceduralRoadGraph:ReserveDepotAhead()` with a clean Pass-1 preference to place relocated Factory Depots on single-road straight stretches with zero parallel sidepaths (`20/20` clean single-road placements across a 10-seed audit).
  - **Pushed `BackFogBarrier` Further Back & Protected Active Factory Depots (`MapService`):**
    - Increased `BACK_BARRIER_LAG` from `4` ↁE`8` cells (`~800+` studs behind `maxReachedSpine`) and `BACK_BARRIER_MIN_SPINE` from `2` ↁE`3` (activates after `maxReachedSpine >= 11`) so the dark fog never feels claustrophobic or chases right behind the van's bumper.
    - Raised `SPINE_BACK` (`5` ↁE`9`), `DESPAWN_SPINE_BACK` (`6` ↁE`11`), `SPAWN_RADIUS` (`850` ↁE`950`), and `DESPAWN_RADIUS` (`950` ↁE`1100`) so reversing all the way back to the fog wall never exposes bare ground or chunk pop-in.
    - Clamped `BackFogBarrier` behind `currentDepotSpine - 4` while `ShiftGateBarrier` is active so the fog wall never encroaches onto the Factory Depot yard, and snapped `BackFogBarrier` heading cleanly to cardinal road axes.
- **Studio Paths Modified/Created:**
  - `ServerScriptService.Server.Services.MapService` (modified)
  - `ServerStorage.Modules.ProceduralRoadGraph` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:**
  - Verified with a 10-seed depot placement audit (`20/20` clean single-road depot placements) and live in Play mode (`ShiftGateWall = 2048ÁE8ÁE CanCollide=true`, `BackFogBarrier = false` at `Z = -550`, spawns `904` studs behind at `VanZ = -1510`, zero console errors). Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create.


---

## 2026-11-20  ERiplatki (via Claude) (Rear door leaf decorations now swing with the rear doors)
- **Summary of Changes:** Fixed exterior (and interior) decorations on the rear doors staying in place when the rear doors open. `RearDoors.LeafDetailL` and `LeafDetailR` (48 parts each: stencils, hazard chevrons, window bezels/bars, hinge straps, kick plates, handle guards, tape, liners, grab handles) were never assigned an owner in `VanDrive`, so they were welded to the chassis. `VanDrive` now assigns every part in `LeafDetail<side>` to its `RearDoor<side>` root, so the existing `WeldConstraint` pass welds them to the door leaf. No parts are anchored at runtime, all affected parts are non-colliding and massless.
- **Studio Paths Modified/Created:**
  - `Workspace.DeliveryVan.VanDrive` (modified, "The game part" placeId 93445054108906)
- **New Dependencies:** None.
- **Next Steps / Known Issues:** Verified in Play mode (Server): all 96 `LeafDetail` parts welded to their own `RearDoor` root; with `RearDoorL` swung 110 deg about its hinge a detail part moved 5.22 studs in world with 0.0001 max drift relative to the door. Sliding door check: all 41 `SlidingDoor` child parts (incl. the `XD_*` decor) were already welded to `DoorPanel` and moved 7.02 studs with 0.0001 drift, and no `ExtraDetail` part sits on the sliding door's footprint, so I found nothing left behind on the side door; if something still stays put there, tell me which piece. Not visually inspected from a player camera. Deliberately still on the body: `RearHinge*` barrels, tail/reverse lights, `ExtraDetail.Rear` (`RearHeader`, `HighBrake`, `PlateLight` straddle the door gap). Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - **Sealed `BackFogBarrier` Full-Map Width & Locked East-West Orientation (`MapService`):**
    - Fixed the bug where `BackFogBarrier` rotated 90° sideways on East/West lateral road jogs (and was narrower than the flanking forest), letting players drive right around the fog through the woods.
    - Locked `BackFogBarrier` strictly to East-West orientation facing North (`-Z`) and widened both the invisible collision wall (`BackFogWall_L/R`) and all 4 vertical-gradient dark fog curtains (`BackFogSheet_1..4_L/R`) to two `1,600`-stud halves (`3,200` studs total, `X = [-1639 .. +1561]`, extending hundreds of studs beyond both outermost forest boundaries) with a `600`-stud billowing mist emitter bar across the road and shoulders.
  - **Tuned `BackFogBarrier` Distance Slightly Further Back (`MapService`):**
    - Added real North-South `maxReachedGz` tracking (`BACK_BARRIER_LAG = 11`, `BACK_BARRIER_GZ_LAG = 10`) so East/West jogs never shrink the actual world distance behind the van (~`1,000 E,200` studs behind  Ecomfortable breathing room without feeling too far away).
    - Raised active Factory Depot clamp to `8` cells (`currentDepotSpine - 8` / `currentDepotGz - 8`) while `ShiftGateBarrier` is active, and expanded streaming keep bounds (`SPINE_BACK = 12`, `DESPAWN_SPINE_BACK = 14`, `SPAWN_RADIUS = 1100`, `DESPAWN_RADIUS = 1250`, reverse spawn boost `16`).
- **Studio Paths Modified/Created:**
  - `ServerScriptService.Server.Services.MapService` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:**
  - Verified live in Play mode (`SpanX=[-1639 .. 1561]`, `Total=3200 studs`, `CanCollide=true/true`, `WallLook=(0, 0, -1)`, `DistBehind=1204 studs` at `VanZ=-1709`, zero console errors). Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - **Press-Toggle `[V]` 3rd-Person Chase Cam & Hold `[LeftAlt / MMB / R3]` Look Back / Window Lean-Out (`VanDrive`, `VanController`, `VanAnimController`):**
    - **`Workspace.DeliveryVan.VanDrive`:**
      - Added `"RollWindowDown"` (shared `setWindowTarget` helper reused by `toggleWindow`; idempotently rolls `L`/`R` open if `winTarget[side] < 0.5`, skips if `WindowBroken`, blocks if `WindowCover` is up) and `"LeanBack"` `VanControl` remote handlers setting replicated `Player` attribute `VanLookBackSide` (`"L"`, `"R"`, or `""`).
      - Added Heartbeat/exit/seat-switch sanitization so `VanLookBackSide` clears automatically if the player leaves or switches seats, drops window roll below `0.55`, closes the cover, or faces an approaching/active Window Monster.
    - **`StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController`:**
      - Converted `[V]` / `ButtonSelect` from per-frame `IsKeyDown` hold polling into `ToggleChaseCam()` (`chaseCamToggled`), auto-resetting when exiting the van and clearing on `SetChaseCamBlocked(true)`. Updated `VanSeatHint` text to `[C] Switch seat  •  [V] 3rd Person  •  Hold [Alt/MMB] Look Back`.
      - Implemented Hold Look Back (`LeftAlt` / `MouseButton3` / `ButtonR3`):
        - **3rd Person:** Smoothly orbits `180°` in front of the van looking backward with raycast collision clamping.
        - **1st Person Cab (`Driver` `L` / `Passenger` `R`):** Blocks with a toast if `WindowCover` is raised; leans immediately if shattered or `WindowRoll >= 0.75`; otherwise fires `"RollWindowDown"` until `WindowRoll >= 0.70`, then leans camera outside looking back down the van flank with world raycast collision clamping, speed-scaled rushing wind SFX (`VanLeanWindSfx` in `SoundService`), and speed-scaled camera shake; leaves window down on release; snaps back inside with a camera jolt (`"GET BACK INSIDE!"`) if `WindowApproachSide` or `WindowThreatSide` activates on that side.
        - **`RearPassenger`:** Smoothly turns camera toward the rear cargo doors without touching cab windows.
      - Added public API `ToggleChaseCam()`, `IsLookingBack()`, and `IsLeaningOut()`.
    - **`StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController`:**
      - Added `VanAnimSillBraceL` / `VanAnimSillBraceR` door-sill attachments and replicated R6 (`RootJoint`) / R15 (`Waist`) + `Neck` procedural lean-out and backward look twist driven by `VanLookBackSide`, keeping the driver's right hand on the steering wheel (`gripR`) while bracing the outer hand on the open window sill.
- **Studio Paths Modified/Created:**
  - `Workspace.DeliveryVan.VanDrive` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController` (modified)
- **Repository Files Modified:** `DEVLOG.md`.
- **New Dependencies:** Replicated `Player` attribute `VanLookBackSide`; `SoundService.VanLeanWindSfx`; door-sill attachments `VanAnimSillBraceL` / `VanAnimSillBraceR`.
- **Next Steps / Known Issues:**
  - Verified in Play mode: `VanSeatHint` displayed `"[C] Switch seat  •  [V] 3rd Person  •  Hold [Alt/MMB] Look Back"`, `VanAnimSillBraceL/R` created (`true/true`), `RollWindowDown` rolled `WindowRollL` from `0.00` past `0.73` to `1.00`, `LeanBack(true)` replicated `VanLookBackSide="L"` and shifted `RootJoint.C0` to `(-1.85, 0.17, -0.17)`, releasing left `WindowRollL=1.00` and returned `RootJoint.C0` to `(-0.02, 0.00, -0.00)`, and `WindowCoverL=true`, `WindowApproachSide="L"`, `WindowThreatSide="L"`, and seat exit all auto-cleared `VanLookBackSide` to `""`. Zero game script errors (`get_console_output`), Studio returned to `Edit` mode (`VirtualInputManager:SendKeyEvent` lacks `RobloxScript` capability in `execute_luau`, so live keyboard/camera testing of `[V]` toggle and `[Alt]` hold feel should be done interactively in Play). Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ECopilot SDK
- **Summary of Changes:** Added a large, bright red anchored test part to confirm live Studio editing.
- **Studio Paths Modified/Created:** `Workspace.StudioEditTestRedPart`
- **New Dependencies:** None.
- **Next Steps / Known Issues:** Test part is non-colliding and can be removed after verification. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  ERiplatki (via Antigravity)
- **Summary of Changes:**
  - **Built & Finished Monster #3  EThe Driver-Side Door-Ripper (`Monster3_DoorRipper`, `DoorMonster`, `DoorMonsterController`):**
    - **`ReplicatedStorage.Assets.Monsters.Monster3_DoorRipper`:** Built articulated 16-child procedural horror rig (`Root`, `Torso`, `Head` with glowing amber->crimson eyes + `EyeLightAnchor` `PointLight`, unhinging toothed `Jaw`, `UpperArmL/R` `2.05`, `ForearmL/R` `2.15`, clawed `HandL/R`, `UpperLegL/R` `1.95`, `LowerLegL/R` `2.05`, taloned `FootL/R`).
    - **`ServerStorage.Modules.Monsters.DoorMonster`, `MonsterService`, & `NetDefs`:**
      - Added `NetDefs.DoorMash` (`RateLimitPerSec = 28`, `MinInterval = 0.025`) wired in `MonsterService:Start()` to `doorMonster:RequestMash(player)`.
      - Implemented full state machine (`Approach` -> `Threat` -> `Repelled` / `Ripping`): spawns naturally only while actively driving (`MinDriveSpeed = 24`) and mutually exclusive with `WindowMonster` / `ChaseMonster`; during `"Threat"`, `DoorThreatProgress` decays (`0.155..0.215`/s) with periodic yanks (`1.35s`) swinging `DoorThreatAngle` (`2°..62°`), while driver `[E]` mashes (`+0.095`) fight back to `1.0` (`_repel()`, slams door shut). On failure (`_triggerRip()`), flings door to `78°`, sets `VanCoastUntil` (`6.5s`, maintaining `>= 46` studs/s rolling velocity), deducts `10s` shift time, exempts movement via `AntiExploitService`, destroys `DriverSeat.SeatWeld`, and ejects the driver (`-35` HP, non-lethal above `10` HP) outside the left door while the van keeps rolling down the road.
      - Added Cmdr command `doormonster` / `dm` (`spawn | threat | rip | repel | clear`) and mutual-exclusion guards in `WindowMonster` & `ChaseMonster`.
    - **`Workspace.DeliveryVan.VanDrive` & `VanController`:**
      - Physically rotates `DoorLowerL` via `DoorThreatAngle`, blocks cab entry/exit, `[C]` seat switch out, and Look Back lean-out on `"L"` during `DoorThreatActive`/`DoorThreatState`, disables left `DoorPrompt` so `[E]` isn't intercepted during mash, and switches `VanDrive` / `VanController:stopDriveSession()` to free-rolling wheel torque (`1400` vs `60000`/`70000` brake) while `VanCoastUntil` is active.
    - **`StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController` & `ControllerList`:**
      - Registered controller driving analytical 2-bone arm & leg IK (`BulkMoveTo`) so hands stay locked onto moving `DoorHandleL` & `DoorLowerL` and feet plant on the running board, plus sprint-and-leap approach, tumbling repel, cab lunge rip, local mash prediction HUD (`PlayerGui.DoorMonsterHUD`) with `[E]`/`ButtonX`/touch button + pulsing vignette, zero-drift camera shake + brief `0.55s` shock glance, `SetChaseCamBlocked` safety, and shaped built-in spatial SFX.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Assets.Monsters.Monster3_DoorRipper` (created)
  - `ReplicatedStorage.Shared.NetDefs` (modified)
  - `Workspace.DeliveryVan.VanDrive` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified)
  - `ServerStorage.Modules.Monsters.DoorMonster` (created)
  - `ServerStorage.Modules.Monsters.WindowMonster` (modified)
  - `ServerStorage.Modules.Monsters.ChaseMonster` (modified)
  - `ServerScriptService.Server.Services.MonsterService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
  - `ServerScriptService.Cmdr.Commands.doormonster` & `doormonsterServer` (created)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:** Replicated remote `NetDefs.DoorMash`; van attributes `DoorThreatActive/State/Start/Duration/Progress/Open/Angle/MashSeq/YankSeq/VictimUserId/EventSeq` & `VanCoastUntil`; `DoorLowerL` attribute `DoorHingeLocalL`.
- **Next Steps / Known Issues:**
  - Verified live in Play mode: `NetDefs.DoorMash` & `Remotes.DoorMash` active (`true/true`); forced `"Threat"` opened `DoorLowerL` (`DoorThreatAngle = 40.74°`, `2.715` studs door travel) and 7 `[E]` `RequestMash` inputs repelled (`DoorThreatState = "Repelled"`, `DoorThreatAngle = 0.00°`, `0.000` stud closed error); Client spawned 16-child `DoorRipperActive` in `Workspace.DoorMonsterClientRig` with `PlayerGui.DoorMonsterHUD` (`TouchMashButton`, `ApproachBanner`, `MashBarFrame`); `ForceRip()` flung door to `78.0°`, extracted driver out the left side (`Seat=nil`, `PlayerLocalX=-7.50`, `HP=100.0->65.0`, `Pen=10s`), and kept the driverless van rolling (`FwdSpd=35.93`, `Rolled=18.52` studs with `CoastRem=5.63s`); `Reset()` restored `DoorThreatActive=false`, `DoorThreatAngle=-1.0`, and `0.000` stud closed error. Zero game script errors (`get_console_output`), Studio returned to `Edit` mode. Remember to **Commit Drafts** in Team Create.


---

## 2026-11-20  ERiplatki (via Claude)
- **Focus:** Van Upgrades v1: shop GUI + 3 simple upgrades (kept minimal on request).
- **Summary of Changes:**
  - Built the `VanUpgrades` garage shop GUI (opens from the existing `ShopService` `OpenShop` remote when ShopId is `VanUpgrades`): dark panel with cash readout, 3 upgrade rows (name, description, level pips, price button, MAXED state), status line, and an X close button (`Modal = true` so the mouse is freed in first person). Auto-closes if the player walks more than 30 studs from `StartArea.VanUpgradeStation`.
  - New server `UpgradeService`: buys with team cash via `ShiftService:SetCash`, only while the shift phase is `Prep` (between shifts). Levels live in memory for the server session and are mirrored as `Upg<Id>` attributes on `Workspace.DeliveryVan`.
  - Upgrades (3 levels each): **Engine Tuning** (+8 studs/s top speed per level, costs 200/400/700), **Boost Tank** (boost drains 15% slower per level, 150/300/500), **Cargo Rack** (+4 package capacity per level, 150/300/450). All numbers live in `ReplicatedStorage.Shared.VanUpgrades`.
  - `VanController` now adds the Engine bonus to `MAX_SPEED` and scales `BOOST_DRAIN` by the Boost Tank multiplier. `ChuteService` now uses `BASE_MAX_BOXES (24) + Cargo Rack bonus` and keeps the van `MaxCargoBoxes` attribute in sync.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.VanUpgrades` (created)
  - `ReplicatedStorage.Shared.NetDefs` (modified)
  - `ServerScriptService.Server.Services.UpgradeService` (created)
  - `ServerScriptService.Server.Core.ServiceList` (modified)
  - `ServerScriptService.Server.Services.ChuteService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.UpgradeShopController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified)
- **New Dependencies:**
  - Remotes (`NetDefs`): `UpgradeAction` (C2S: `"Buy", upgradeId` or `"Refresh"`), `UpgradeState` (S2C: `{ Levels, Cash, CanBuy, Msg }`).
  - `DeliveryVan` attributes: `UpgEngine`, `UpgBoostTank`, `UpgCargoRack` (level 0-3). Existing `MaxCargoBoxes` is now `24 + 4 * UpgCargoRack`.
  - Client `ScreenGui`: `PlayerGui.VanUpgradeShop`.
- **Next Steps / Known Issues:**
  - Verified in live Play mode: GUI builds and opens near the station, buys deducted cash correctly (`$1000 -> $500` after 3 buys), van attributes updated (`UpgEngine/UpgBoostTank/UpgCargoRack = 1`, `MaxCargoBoxes = 28`), insufficient-cash message shown, auto-close works from 147 studs away. Zero game script errors. Not visually inspected (screen capture is unreliable in Play mode) and the speed/boost effect was not driven in a real drive test.
  - Upgrade levels are NOT saved yet (reset when the server restarts); hook `UpgradeService` into `DataService` / `ProfileStore`. Cash is shared team cash.
  - Not built yet from the Planned list: tracker screen upgrade, window covers, headlights/horn, tires, rear camera/cargo lock, flashlight. `PersonalUpgrades`, `Weapons`, `Stamina`, `Gear` shops still have no UI.
  - Studio was in Play mode partway through (started by another editor); I waited for it to end by itself before editing. Remember to **Commit Drafts** in Team Create.


---

## 2026-11-20 - Riplatki (via Claude)
- **Focus:** Box carrying pose (replaces the box floating in front of the player).
- **Summary of Changes:**
  - New client `CarryAnimController`: while a player's `CarryingPackage` attribute is true, both arms swing up and forward and squeeze slightly onto the box sides (R6 shoulder `Motor6D.C0` solved relative to the saved default, with the walk-cycle `Transform` cancelled so the arms stay steady). Eases in and out, runs for every character on every client so other players see it, and is skipped while seated or dead (the van animation owns the limbs there). R15 gets a simple shoulder-only fallback.
  - `PackageService`: the carried box is now welded hugging the chest, `hrp * CFrame.new(0, 0.15, -(0.65 + box.Size.Z/2))`, instead of floating 2.5 studs out.
- **Studio Paths Modified/Created:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.CarryAnimController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
  - `ServerScriptService.Server.Services.PackageService` (modified, pickup weld offset only)
- **New Dependencies:** None (reads the existing `CarryingPackage` player attribute).
- **Next Steps / Known Issues:**
  - Verified in Play mode on an R6 character using a test box and the attribute: arms raised forward and symmetric (hands at `x = +-1.26, z = -1.55` relative to the root, box center at `z = -1.85`), then arms returned to the neutral pose after release. Not seen visually and the real pickup prompt was not exercised because of the issue below. Arms overlap the box sides slightly on the widest boxes; tune `SQUEEZE` / `RAISE` in the controller if it looks off.
  - **Blocking issue, not mine:** `ServerScriptService.Server.Services.ShopService` currently has literal `\t` characters in its source (parse error at line 23, from someone's in-progress personal-upgrades edit), so the server `Bootstrap` fails and no services start in Play mode until it is fixed. Left untouched to avoid colliding with the other editor.

---

## 2026-11-20 - Riplatki (via Claude)
- **Focus:** Fix "game loop won't start / chute won't drop boxes".
- **Root cause:** `ServerScriptService.Server.Services.ShopService` had 101 literal `\t` text sequences in its source (someone's in-progress personal-upgrades edit was saved with escaped tabs), giving a parse error at line 23. `ServiceList` requires every service, so the whole server `Bootstrap` failed: no `ShiftService`, `ChuteService`, `MapService` etc. started, so no shift and no box drops.
- **Fix:** Replaced the leading literal `\t` sequences in `ShopService` with real tabs (content otherwise unchanged; it still contains the Health/Speed `UPGRADE_CONFIGS` work in progress). Then compiled all 181 scripts in `ServerScriptService`, `ServerStorage`, `ReplicatedStorage`, `StarterPlayer`, `StarterGui` and `Workspace` with `loadstring`: 0 failures.
- **Studio Paths Modified:** `ServerScriptService.Server.Services.ShopService` (whitespace fix only).
- **New Dependencies:** None.
- **Next Steps / Known Issues:**
  - Verified in Play mode: no script errors, services running (`leaderstats`, `ProceduralMap`, `ShiftState` remote, `MaxCargoBoxes = 24` set by `ChuteService`). I did not back the van into the chute to watch boxes drop.
  - Tip for whoever edits scripts through MCP/AI tools: if a script suddenly fails with `Expected identifier ... got '\'`, the source has literal `\t`/`\n` escapes; check with `loadstring(script.Source)`.

---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - **Nocturnal Horror Lighting, Silhouette Mist & Shadow-Casting Van Headlights (`Lighting`, `DeliveryVan`, `MapService`):**
    - Replaced midday lighting (`ClockTime = 11.43`, bright flat ambient, thin `0.26` `Atmosphere`) with deep midnight horror lighting (`ClockTime = 0.0`, `Brightness = 0.60`, `ExposureCompensation = 0.0`, `Ambient = (14, 19, 24)`, `OutdoorAmbient = (24, 34, 42)`, `GlobalShadows = true`) and classic dark-slate nocturnal silhouette fog (`FogColor = (32, 48, 58)`, `FogStart = 20`, `FogEnd = 290`, overcast `Sky` with no celestial orbs/stars) so towering dead trees loom as dark silhouettes out of the mist while `StartArea` stays warmly lit by its 24 `WarehouseLights`. Enforced on server startup via `MapService.applyNocturnalLighting()` so time never drifts.
    - Tuned `Lighting.HorrorGrade` (`Contrast = 0.22`, `Saturation = -0.32`, cold tint `(228, 240, 246)`) and `Lighting.Bloom` (`Intensity = 0.65`, `Size = 30`, `Threshold = 1.15`) so headlights, taillights, streetlamps, porch lamps, and monster eyes pierce the mist.
    - Upgraded `DeliveryVan.Cab.HeadlightL/R.SpotLight` to **`Shadows = true`** (`Brightness = 6.0`, `Range = 60`, `Angle = 74`, warm-white `(255, 244, 218)`) and disabled `CastShadow` on 45 front fascia/bezel/grille parts right around the lenses so the van's own grille never blocks its shadow-casting beam.
  - **Subtle Film Grain + Dark Vignette & Moderate Camera Motion (`AtmosphereCameraController` & `ControllerList`):**
    - Created `StarterPlayer.StarterPlayerScripts.Client.Controllers.AtmosphereCameraController` (registered in `ControllerList`) with a lightweight `HorrorAtmosphereOverlay` `ScreenGui` (`DisplayOrder = -5`, strictly beneath HUD/menus): 4-edge `UIGradient` soft dark vignette (subtly deepens outdoors & at high speed) + ultra-subtle faint film lines + 44 pooled 18 Hz animated film grain specks (**no** `REC` text).
    - Layered moderate, motion-sickness-safe additive camera motion (`Camera - 8` pre-strip, `Camera + 8` post-apply, zero `hum.CameraOffset` override, zero aim drift, fully compatible with `VanController`, `WindowMonsterController`, `ChaseMonsterController`, and `DoorMonsterController`):
      - **On-Foot:** Smooth figure-8 walk/sprint head-bob, subtle idle breathing sway, and light strafe roll (`≤ 1.4°`).
      - **In-Van Driving:** Speed- and road-surface-scaled rumble (`Road_DamagedRough` `1.65×`, `Road_Cracked` `1.25×`, off-road `1.45×`), gentle corner banking roll (`≤ 1.8°`), smooth speed FOV push (`+4.5°` stacking cleanly with `VanController`'s `[Q]` Boost FOV), and damped collision jolts.
    - Left player flashlight mechanics untouched as requested.
- **Studio Paths Modified/Created:**
  - `Lighting` (`ClockTime`, `Ambient`, `OutdoorAmbient`, `FogColor/Start/End`, `Sky`, `HorrorGrade`, `Bloom`; removed `Atmosphere`)
  - `Workspace.DeliveryVan.Cab.HeadlightL/R` & front fascia parts (modified)
  - `ServerScriptService.Server.Services.MapService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.AtmosphereCameraController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:**
  - Client `PlayerGui.HorrorAtmosphereOverlay` (`ScreenGui`, `DisplayOrder = -5`).
- **Next Steps / Known Issues:**
  - Verified live in Play mode: confirmed midnight silhouette lighting (`ClockTime = 0.0`, `Fog = 20..290`, `HeadlightL/R Shadows = true`), `HorrorAtmosphereOverlay` (`DisplayOrder = -5`, `HasREC = false`, `GrainAnimated = true`), zero idle/walk camera drift (`0.048° E.066°`), visual `screen_capture`s of warm Factory interior readability, in-cab windshield driving view, and exterior chase view with eerie silhouetted dead trees against cold dark-slate mist, and zero console errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - **Slightly Brighter Midnight Lighting & 145-Stud Long-Throw Van Headlights (`Lighting`, `MapService`, `DeliveryVan`, `VanDrive`):**
    - Gently lifted midnight horror lighting (`ExposureCompensation = 0.16`, `Brightness = 0.72`, `Ambient = (20, 27, 33)`, `OutdoorAmbient = (32, 45, 55)`, `FogColor = (36, 52, 64)`, `FogStart = 32`, `FogEnd = 340`, synced in `MapService.applyNocturnalLighting()`) so first-person highway driving is clearly readable without losing the eerie misty silhouette atmosphere.
    - Upgraded `DeliveryVan.Cab.HeadlightL/R` into 3-stage ~145-stud long-throw warm-white highway beams using zero-mass `Attachment` relays (`SpotLight` primary `Shadows = true`, `HeadlightMidRelay` at `-36` studs, `HeadlightFarRelay` at `-82` studs, plus subtle volumetric `HeadlightCone` `Beam`s) and updated `VanDrive` so `[L]` cleanly toggles all 6 `SpotLight`s and 2 `Beam`s together.
  - **Advanced Tactical `[F]` Flashlight Tool  EDrop-In Model Ready (`FlashlightService`, `FlashlightController`, `NetDefs`, `ServiceList`, `ControllerList`):**
    - Created `FlashlightService` + minimal placeholder `Tool` template (`ReplicatedStorage.Assets.Tools.Flashlight` with `Handle` + `LensAttachment` ready for a future custom 3D model), granting it on spawn and replicating `FlashlightOn` per player via `NetDefs.FlashlightToggle`.
    - Created `FlashlightController` with `[F]` toggle & tool-click support (works seamlessly with default Backpack CoreGui disabled), realistic dual-concentric tactical optics (`32°` shadow-casting `HotspotLight`, `70°` outer `SpillLight` halo, forward `FarSpot`, and volumetric `VolumetricCone` `Beam`), smooth spring-lagged wrist inertia + walk bob + `120`-stud raycast aim convergence, co-op remote player rendering, ProSoundEffects click SFX (`rbxassetid://9114480271`), infinite battery, and erratic monster-proximity beam flicker.
  - **True Fullscreen `EditableImage` VHS Static (`AtmosphereCameraController`):**
    - Replaced the 44 sparse floating dots with 4 pre-baked `128ÁE28` procedural monochrome VHS static snow `EditableImage` frames (tiled fullscreen via `ImageContent` and cycled at 24 FPS with random offset jitter), 48 interlaced CRT scanlines, 2 drifting horizontal VHS tracking shimmer bars, and soft dark vignette  Ezero `REC`/timer/date text clutter.
    - Added dynamic monster threat scaling (`ChaseActive`, `WindowThreatSide`, `WindowApproachSide`, `DoorThreatActive`): subtle & clean during normal driving (`ImageTransparency = 0.915`), intensifying noticeably during active threats (`~0.76 E.80` with stronger tracking bars & tighter vignette).
  - **Realistic, Optimized Dynamic Rain, Muffled Van Audio & Outdoors-Only Refractive Camera Droplets (`RainController` & `ControllerList`):**
    - Created `RainController`: defaults to calm **Light Drizzle** and smoothly ramps into an **Extremely Intense Heavy Storm** whenever `DeliveryVan:GetAttribute("ChaseActive") == true` (`Rate 55 ↁE280`, heavier wind acceleration, ground splashes, and storm audio).
    - Uses a 4-curtain exterior perimeter rain rig (`RainFront/Back/Left/Right`) positioned strictly outside `DeliveryVan`'s hull plus `160`-stud upward roof raycasts so **zero** rain ever falls inside the van or Factory.
    - Plays balanced ProSoundEffects rain loops (`rbxassetid://9112857056` drizzle + `rbxassetid://9112853286` heavy storm) with smooth `-24 dB` high-cut `EqualizerSoundEffect` interior muffling when inside `DeliveryVan` or under the Factory roof.
    - Renders 14 pooled refractive `Enum.Material.Glass` camera lens water droplets streaking down the lens **strictly when outdoors under open sky** (instantly evaporating inside `DeliveryVan`, Factory, or under roofs).
- **Studio Paths Modified/Created:**
  - `Lighting` & `Workspace.DeliveryVan.Cab.HeadlightL/R` (modified)
  - `Workspace.DeliveryVan.VanDrive` (modified)
  - `ReplicatedStorage.Shared.NetDefs` (modified)
  - `ServerScriptService.Server.Services.MapService` (modified)
  - `ServerScriptService.Server.Services.FlashlightService` (created)
  - `ServerScriptService.Server.Core.ServiceList` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.AtmosphereCameraController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.FlashlightController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.RainController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:**
  - Remote (`NetDefs`): `FlashlightToggle` (C2S).
  - Player Attribute: `FlashlightOn` (boolean).
  - Template Tool: `ReplicatedStorage.Assets.Tools.Flashlight` (`Handle` + `LensAttachment`).
  - Verified free ProSoundEffects Audio IDs: `rbxassetid://9112857056` (drizzle), `rbxassetid://9112853286` (heavy storm), `rbxassetid://9114480271` (flashlight click).
- **Next Steps / Known Issues:**
  - Verified live in Play mode across all scenarios: Factory interior (`VHS CalmTrans=0.915`, `HighGain=-24.0dB`, `ActiveDrops=0`), inside `DeliveryVan` (`[L]` toggles `6/2 -> 0/0 -> 6/2`, `HighGain=-24.0dB`, `ActiveDrops=0`, in-cab `screen_capture` confirming crisp 145-stud lit highway visibility through rain & mist), outdoors on foot (`HighGain=0.0dB`, `ActiveDrops=3`, `[F]` flashlight `Hotspot/Spill/Far/Cone` verified via `screen_capture`), and Chaser Heavy Storm (`VHS ThreatTrans=0.802`, `Rain Rate=280`, `StormVol=0.400`, `OutdoorsLensDrops=13`, flashlight flickering `5.78..6.33`), with zero console errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create.


---

## 2026-11-20  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - **Flashlight Artifact Removal, 3rd-Person Forward Aim & Upgraded Dual-Ring Optics (`FlashlightController`, `DeliveryVan`):**
    - Removed the untextured rectangular `VolumetricCone` `Beam` from `FlashlightController` (and untextured `HeadlightCone` `Beam`s from `DeliveryVan.Cab.HeadlightL/R`, keeping all 6 long-throw headlight `SpotLight`s intact) so no translucent flat box ever renders against walls.
    - Updated `FlashlightController` so in **3rd person** (`camDist >= 2.2`) the flashlight points strictly straight forward in front of the character (`hrp.CFrame.LookVector`) and never chases the mouse/camera, while **1st person** retains smooth spring-lagged camera aiming.
    - Sharpened the flashlight optics for a punchier, more realistic tactical beam: tight `26°` `9.0`-brightness shadow-casting `HotspotLight`, soft `68°` `1.5`-brightness cool-blue `SpillLight` halo, `30°` `3.2`-brightness `FarSpot` relay, and subtle foreground `BounceLight` (`PointLight`).
  - **Tighter Horror Fog View Distance (`Lighting`, `MapService`):**
    - Tightened nocturnal fog (`FogStart = 20`, `FogEnd = 185`, `FogColor = (28, 42, 52)`, `ExposureCompensation = 0.14`, `Brightness = 0.68`, synced in `MapService.applyNocturnalLighting()`, tightening further to `FogEnd = 152` during Chaser heavy storms) so distant trees and houses vanish into thick mist while the road ahead stays readable under the headlights.
  - **Lighter, Cleaner VHS Static (`AtmosphereCameraController`):**
    - Backed off VHS overlay opacity for clear driving visibility while preserving the VHS aesthetic (`VHSStaticSnow` `0.955` calm ↁE`~0.875 E.919` threat, `VHSScanlines` `0.968`, `VHSTrackingBar` `0.98 ↁE0.90`, softer vignette `0.30 E.36`).
  - **100ÁERicher Rain Visuals, Louder Outdoor Audio, Clearly Audible Muffled Interior Audio & Slightly Larger Outdoors Droplets (`RainController`):**
    - Upgraded to **8 depth-layered exterior rain curtains** (`4` close crisp curtains + `4` wider outer sheets strictly outside `DeliveryVan`'s hull, `Drizzle 35..95` ↁE`Storm 180..440`), added wind-blown `StormWindMist` sheets during Chaser storms, and boosted wet-road `SplashDrops` (`55 ↁE240`).
    - Upgraded rain audio to **4 official ProSoundEffects loops** (`DrizzleLoop` `9112857056`, `HeavyStormLoop` `9112853286`, `StormWashLoop` `9112856394`, plus dedicated muffled `InteriorMuffledLoop` `9112852671` at `0.58 ↁE1.05` inside `DeliveryVan` and `0.45 ↁE0.88` under roofs with `-9.5/-13.5 dB` high-cut & `+4.2/+4.5 dB` low-boost EQ) so muffled rain is unmistakably audible inside the van and Factory during both drizzle and Chaser storms (fixing the previous near-silent shelter mix).
    - Slightly enlarged the pooled refractive `Glass` lens droplets (`0.044..0.082`, pool of `15`), still strictly outdoors under open sky with zero droplets inside `DeliveryVan` or Factory.
- **Studio Paths Modified/Created:**
  - `Lighting` & `Workspace.DeliveryVan.Cab.HeadlightL/R` (modified)
  - `ServerScriptService.Server.Services.MapService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.FlashlightController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.AtmosphereCameraController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.RainController` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:** Additional verified free ProSoundEffects Audio IDs: `rbxassetid://9112856394` (storm wash), `rbxassetid://9112852671` (muffled interior rain loop).
- **Next Steps / Known Issues:** Verified live in Play mode across all scenarios: Factory interior (`Fog = 20..185`, `SnowT = 0.955`, `InteriorMuffledLoop = 0.45` + `DrizzleLoop = 0.28` at `-9.5/-13.5 dB`, `0` droplets), outdoors on foot (`BEAM_BOXES = 0`, 4 upgraded optics active, 3rd-person aim verified `dotHrp = 1.000 / dotCam = 0.001`, `DrizzleLoop = 0.58`, `15` slightly larger droplets `MaxSize = 0.065`), inside `DeliveryVan` calm drizzle (`Headlights = 6/6 ON`, `HeadlightBeams = 0`, `InteriorMuffledLoop = 0.58` + `DrizzleLoop = 0.31`, `0` on-screen droplets, in-cab `screen_capture` confirming crisp road visibility and hidden far trees/houses), and inside `DeliveryVan` during Chaser Heavy Storm (`FogEnd = 152`, `SnowT = 0.919`, `8` curtains `180..440` + `StormWindMist = 32` + `SplashDrops = 240`, `InteriorMuffledLoop = 1.05` + muffled `HeavyStormLoop = 0.57` + `StormWashLoop = 0.35`, `0` on-screen droplets), with zero game script errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create (`MapService`, `FlashlightController`, `AtmosphereCameraController`, `RainController`).


---

## 2026-11-20 - Riplatki (via Claude)
- **Focus:** Door-Ripper felt empty: added the driver's door-fight animations (both hands on the door, punches and kicks) and monster hit reactions.
- **Summary of Changes:**
  - **Driver (`VanAnimController`):** while `DoorThreatState` is `Threat` (and `Repelled`, for the final slam) the driver lets go of the wheel and hauls the driver door shut with BOTH hands (left on the inner handle, right just ahead of it; targets follow the swinging `DoorLowerL`). The torso braces/twists toward the door (leans further out as `DoorThreatAngle` grows, extra jolt on each yank), and the head turns to watch the monster. Every `[E]` mash fires one limb in rotation: right punch (head), left kick, left punch (chest), right kick. Remote clients see the same strikes from `DoorThreatMashSeq` changes; the local driver strikes instantly through `VanAnimController:TriggerDoorStrike()`. Works for R6 (motor solve) and R15 (IKControl) via the existing channel system.
  - **Fixed a silent bug:** `DoorMonsterController.triggerLocalMash` already called `VanAnimController:TriggerDoorStrike()` but that method never existed, and the `if VanAnimController.TriggerDoorStrike then` guard hid it. It exists now.
  - **Monster (`DoorMonsterController`):** `registerHit()` staggers the monster on every blow: head snap, torso recoil/twist, shoved back off the running board, claw grip slips, one boot skids, jaw screeches, eye light flares, small dark splatter burst (`HitSplatter` `ParticleEmitter` on `DoorRipperAudioAnchor`). Added idle breathing sway and claw scrabbling on the panel while it pries. Other players' clients react to your hits via `DoorThreatMashSeq`.
- **Studio Paths Modified/Created:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md` (Door-Ripper fight animations), `DEVLOG.md`, `LESSONS.md`.
- **New Dependencies:** Client-only attachments on `DeliveryVan.Chassis`: `VanAnimDoorHandL/R`, `VanAnimPunchTipL/R`, `VanAnimKickTipL/R`; `Rig.doorW` blend weight. No new remotes, tags, attributes or DataStore keys (reads existing `DoorThreat*` van attributes).
- **Next Steps / Known Issues:**
  - Verified in Play mode with a seated R6 NPC driver and a forced `doormonster threat`: lean reached about `-1.2..-2.7` studs toward the door, all four limbs swung in a repeating punch/kick rhythm (5-9 peaks in 1.8s), arm tips got within `~0.4` studs of the door grips, `HitSplatter` + monster rig present, `doormonster repel` fired the final shove, and the pose returned to neutral afterwards (`RootJoint.C0.X = 0`). Zero game script errors in the console.
  - **Not tested:** the real local-driver path (needs an actual `[E]` key press, which `execute_luau` cannot send), R15 avatars, and nothing was seen visually (`screen_capture` is unreliable in Play mode). Please play it and tune by feel: `DOOR_LEAN_R6`, `DOOR_HAND_HANDLE`, `DOOR_HAND_EDGE`, `PUNCH_*`, `KICK_*` at the top of `VanAnimController`, and the `hitFlinch` multipliers in `DoorMonsterController`.
  - R6 arms cannot bend, so when the door is pried wide open the hands reach as far as the arm allows while the torso leans out. First-person camera also shifts toward the door with the lean (up to about 2.4 studs).
  - Idea: a door-slam shake/sound for each successful blow, and a dedicated punch whoosh SFX (only verified built-in sounds are used right now). Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20 - OpenCode (Big Pickle)
- **Focus:** Getting in and out of the van no longer teleports the player  Eadded animated step-in, sit-down (rear bench) and stand-up transitions.
- **Summary of Changes:**
  - **`Workspace.DeliveryVan.VanDrive`:** Added a shared animated-seat-transition system that mirrors the proven `[C]` SwitchSeat slide. `animateIntoSeat()` welds the character's HRP to `Chassis` in chassis-local space, tweens it from the standing spot to the seated pose with a small lift/arc (0.72s cab, 0.82s rear), then destroys the weld and calls `Seat:Sit` with canonical `SeatWeld.C0/C1`. Both cab `SeatPrompt` and rear-bench `SeatPrompt` handlers now call it instead of `sitInSeat()` directly.
  - **`exitVanSeat()`:** Replaced the instant `PivotTo` hop with the same welded tween from the seat to the old door-side / cargo-aisle standing spot, then restores velocity and physics. Reuses the existing door-block, raycast and exit-token guards.
  - Character parts are temporarily moved to the `VanSeat` collision group and made `Massless` during a transition (same as the existing seat switch) so the van is not kicked by depenetration; saved values are restored afterwards.
  - **`StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController`:** Transitions reuse the existing `VanSwitch*` braced climb/sit choreography; a new `VanTransitionKind` attribute deepens the crouch for rear sit-down (`EnterRear`) / stand-up (`ExitRear`) and adds a lighter brace for cab entry/exit.
- **Studio Paths Modified/Created:**
  - `Workspace.DeliveryVan.VanDrive` (modified; `VanDrive` source)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController` (modified; ModuleScript source)
  - No new Instances were left in the DataModel (a temporary test remote used during verification was removed).
- **New Dependencies:** New **player attributes** (set/cleared by `VanDrive`, read by `VanAnimController`): `VanTransitionKind` (`EnterFront` / `EnterRear` / `ExitFront` / `ExitRear` / `""`), plus the pre-existing `VanSwitchActive`, `VanSwitchStart`, `VanSwitchDuration`, `VanSwitchFrom`, `VanSwitchTo`, `VanSwitchFromLocal`, `VanSwitchToLocal`, `VanSwitchHops`, `VanSeatRole` now also written for entry/exit. No new RemoteEvents, CollectionService tags, collision groups, or DataStore keys.
- **Next Steps / Known Issues:**
  - Verified in Play mode by temporarily exposing the entry handler to a test remote: rear entry showed `EnterRear` + `VanEnterWeld` active for ~0.8s before `SeatPart = PassengerSeat`; `[Space]`-equivalent `VanControl:FireServer("LeaveSeat")` showed `ExitRear` + `VanExitWeld` active for ~0.8s before `SeatPart = nil`. Console had zero game-script errors (only unrelated plugin warnings).
  - **Not visually verified:** avatar limb IK during the transition, first-person camera feel, and R15 avatars (R6 is this game's default). Tune `TRANSITION_DURATION`, `REAR_TRANSITION_DURATION`, the lift/arc constants near `animateIntoSeat()`, and the `pushDip` weights in `VanAnimController` by feel in Play mode.
  - Directly firing a `ProximityPrompt` from `execute_luau` (`InputHoldBegin`/`InputHoldEnd`) did **not** trigger the server handler; a temporary test remote was used instead and removed. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-20 - Antigravity
- **Focus:** Implemented Monster #7  EThe Forest Hunter / Deep-Forest Boundary Herder (tall antlered Wendigo/Leshy).
- **Summary of Changes:**
  - **Server (`ServerStorage.Modules.Monsters.ForestHunter`, registered in `MonsterService`):** Polls on-foot players every `1.2s` and spawns a stalking encounter (`85 E15` studs away, ground-raycast snapped) when `> 180` studs from both the nearest `ProceduralRoadGraph` cell and `Workspace.DeliveryVan` (and outside `StartArea`). Unobserved hunters creep `22 E8` studs closer into the player's forward path after `4.5s`; direct sight/flashlight spot (`Net` `"ForestHunterSpotted"`) or `<= 32` stud proximity triggers a screech and `24` studs/s charge. Claw attacks deal `-30` HP and apply directional herding knockback toward the nearest road/van (`AntiExploitService:ExemptMovement` + `ForestHunterKnockback`). Automatically retreats and dissolves when reaching road (`<= 42`), van (`<= 35`), `StartArea`, or a seat.
  - **Client (`ForestHunterController`, registered in `ControllerList`):** Builds and drives the 46-part `Workspace.ForestHunter3D` procedural Wendigo/Leshy rig via `BulkMoveTo` (tattered moss shroud, branching antler crown, amber-to-crimson Neon eyes + `PointLight`, blood-red claws, dark mist emitter), checks unobstructed camera FOV / flashlight raycast, plays spatialized built-in audio cues, triggers crimson flash + zero-drift camera shake (`Camera.Value - 5` / `+ 5`), and applies replicated herding knockback on the client-owned `HumanoidRootPart`.
  - **Atmosphere & Admin (`FlashlightController`, `RainController`, Cmdr `forestmonster`):** Added `"ForestHunter3D"` proximity flashlight flicker, smooth rain/ambient audio ducking (`0.08x`) while `Stalk`/`Creep` is active, and Cmdr `forestmonster` (`spawn | creep | charge | attack | clear`).
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.NetDefs` (modified: added `ForestHunterSpotted`)
  - `ServerStorage.Modules.Monsters.ForestHunter` (created)
  - `ServerScriptService.Server.Services.MonsterService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ForestHunterController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.FlashlightController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.RainController` (modified)
  - `ServerScriptService.Cmdr.Commands.forestmonster` & `forestmonsterServer` (created)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`, `LESSONS.md`.
- **New Dependencies:** `ForestHunterSpotted` (`RemoteEvent` C2S); `Player` attributes `ForestHunterActive`, `ForestHunterState`, `ForestHunterPos`, `ForestHunterYaw`, `ForestHunterDist`, `ForestHunterEventSeq`, `ForestHunterLastEvent`, `ForestHunterKnockback`.
- **Next Steps / Known Issues:**
  - Verified in Studio Play mode via `CmdrFunction:InvokeServer`: `forestmonster spawn` (`active=true`, `state=Stalk`, 46-part `ForestHunter3D`, amber eyes), `creep` (`ev=Creep`, `dist=59.4`), `charge` (`state=Charge`, `ev=Screech`, eyes flared crimson), `attack` (`hp=100->70`, `peakVel=73.0`, `disp=13.6` studs), and `clear` (`activeFalse=true`, `modelGone=true`), with zero script errors in `get_console_output`.
  - **Not yet tested in live Play:** natural automatic deep-forest spawn outside the `StartArea` perimeter (tested via Cmdr overrides) and visual appearance in the viewport (`screen_capture` not run). Remember to **Commit Drafts** in Roblox Studio's **Drafts** widget if Team Create Collaborative Editing is active.

---

## 2026-11-21 - Antigravity
- **Focus:** Expanded procedural forest depth to 4 rings (`400` studs) and hardened `ForestHunter` spawn/creep ground validation so it stays in bounds.
- **Summary of Changes:**
  - **`ServerStorage.Modules.ChunkBuilder`:** Increased `FOREST_BORDER_RADIUS` from `3` (`300` studs) to `4` (`400` studs), normalized tree scale `depthT` across `350` studs (`(distFromRoad - 50) / 350`), and balanced per-chunk tree counts across Rings 1 E (`4 E` / `8 E1` / `11 E5` / `12 E5`, shadows disabled on Ring 4, `ForestBoundary` walls on Ring 4 outer edges).
  - **`ServerScriptService.Server.Services.MapService`:** Raised `MAX_SPAWNS_PER_TICK` from `8` to `14` and initial `ResetForShift` streaming budget from `400` to `600` to accommodate Ring 4 forest chunks.
  - **`ServerStorage.Modules.Monsters.ForestHunter`:** Added `trySnapToGroundY` and `_findValidGroundPos` sweeping angle offsets `{ 0, ±0.4, ±0.85, ±1.4, ±2.1, π }` across distance scales `{ 1.0, 0.78, 0.55 }` to reject void/off-map coordinates in `_spawnEncounter` and `_startCreep`, falling back inward toward `safetyTarget` when pinned.
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.ChunkBuilder` (modified)
  - `ServerScriptService.Server.Services.MapService` (modified)
  - `ServerStorage.Modules.Monsters.ForestHunter` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:**
  - Verified in Studio Play mode: `Workspace.ProceduralMap` streamed `133` forest chunks including `27` Ring 4 chunks (`Forest_4_*` / `Forest_-4_*`) and `15` Ring 4 `ForestBoundary` walls; `forestmonster spawn` (`y=50.74` on `Bay_Roof_EastSlope` at spawn) and `forestmonster creep` (`y=53.79` on `Bay_Roof_EastSlope` at spawn) both hit solid geometry cleanly with zero script errors in `get_console_output`.
  - Note: Because `trySnapToGroundY` casts down from `math.max(80, fallbackY + 45)`, testing inside `StartArea` hit the factory roof (`Bay_Roof_EastSlope`), and deep-forest dead trees (`CanQuery = true`) could intercept downward casts if spawned directly above a trunk; verify deep-forest ground snapping (`GrassGround` @ `y=0.86`) out in the woods and lower cast origin or filter `GrassGround` if needed. Remember to **Commit Drafts** in Roblox Studio's **Drafts** widget if Team Create Collaborative Editing is active.

---

## 2026-11-21 - OpenCode (Big Pickle)
- **Focus:** Fixed van-seat transitions kicking/spinning the van, and removed the "hunchback" head look on seated remote players.
- **Summary of Changes:**
  - **`Workspace.DeliveryVan.VanDrive`:** Replaced the short-lived `setCharVanPhysics()` helper with a persistent per-player `vanOccupantPhysics` state. `setVanOccupantGhost()` swaps character parts to the `VanSeat` collision group **only during the welded slide** (entry, exit and `[C]` switch), then restores their original collision group while deliberately keeping `Massless = true`. A `monitorVanOccupant()` heartbeat waits until the avatar is no longer seated in a van seat and its HRP leaves the chassis-local keep-out box (`|X| < 6.5`, `-17 < Z < 17`, `-3 < Y < 16`) before restoring the original `Massless` values.
  - Root cause: the old `task.delay(0.2, restore)` returned collisions while a rear-seat player was still standing **inside** the cargo body (rear exit spot is only `~1.9` studs off the seat, local X `≁E-1.9` vs van wall `≁E±3.25`), so walking/standing up re-enabled limb-vs-cab depenetration and shoved the physics-owned van. Keeping the avatar massless while it is in/near the van removes the impulse without disabling ground collision.
  - **`StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController`:** `HEAD_FORWARD_OFFSET` (`-0.45` studs) is now applied **only when `char == localPlayer.Character`**. Remote avatars keep `rig.defaultNeckC0` position (head/eye rotations for look-back and door-threat still apply), so other players no longer look hunchbacked when seated. The local first-person camera is unchanged because it reads the local head position.
- **Studio Paths Modified/Created:**
  - `Workspace.DeliveryVan.VanDrive` (modified; `VanDrive` source)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController` (modified; ModuleScript source)
  - No new Instances left in the DataModel (a temporary `TempTestEnterSeat` remote used for verification was removed).
- **New Dependencies:** None  Eno new attributes, remotes, collision groups, or DataStore keys. Reuses the existing `VanSeat` group and the player/van attributes from the animated-seat-entry work.
- **Next Steps / Known Issues:**
  - Verified in Play mode: entry/exit/switch all show `CollisionGroup = VanSeat` + `Massless = true` during the slide, then `CollisionGroup = Default` + `Massless = true` while seated/standing inside. After teleporting the player out of the van, `Massless` restored to `false` within `0.8s`. `VanControl:FireServer("LeaveSeat")` and `SwitchSeat:FireServer(targetSeat)` both completed with no game-script errors (only unrelated plugin warnings).
  - **Not visually verified:** whether keeping avatars Massless for the entire time they are in the van changes any other interaction (monster grabs, package pickup, collisions with other players). The keep-out box is intentionally generous; tune the `6.5 / 17 / 16` bounds in `isInsideVan()` if players report walking through van walls or staying ghosted too long. Remember to **Commit Drafts** in Team Create.

### Follow-up same date  Eremaining van hop during transitions
- **Focus:** User reported the van still shifted during the brief transition window and jumped noticeably when switching seats.
- **Root cause:** The welded slide loops were not just translating the character  Ethey also animated a vertical lift and pitch/roll arc into `slideWeld.C0` / `SwitchSlideWeld.C0`. Because the weld is attached to the physics-owned chassis, that arc was transferred straight into the van. Instrumented `[C]` switch showed the chassis lift from `Y=5.76` to `~7.05` with `~5°` tilt and `AssemblyAngularVelocity` spikes up to `1.323`.
- **Fix:** In `Workspace.DeliveryVan.VanDrive`, all three slide loops (enter, exit, `[C]` switch) now interpolate **position only** with `CFrame.new(lerpedPos) * startC0.Rotation`; the `lift`, `hopSin`, `pitch`, `roll` and `rot` terms were removed. The climb/stand/sit arcs are already replicated to clients through the `VanSwitch*` attributes and remain cosmetic only.
- **Verification in Play mode:** Rear entry, rear exit, front exit, rear↔rear switch, and driver→cab switch all kept `chassis.Position.Y = 5.76` with peak `AssemblyAngularVelocity <= 0.015` (previous switch peak `1.323`). Walking a post-exit avatar against the cargo wall produced `peakAv = 0.023` and no Y movement. `loadstring(Source)` passes; temporary `TempTestEnterSeat` remote removed again; no new game-script errors.

---

## 2026-11-21 - Riplatki (via Claude)
- **Focus:** Van still got kicked/spun/flipped if the player moved while getting off the van, switching seats or standing up.
- **Summary of Changes:**
  - **Workspace.DeliveryVan.VanDrive:** Root cause: during the welded slide (enter / exit / [C] switch) the character's HRP is welded to the van, so the Humanoid's walk/jump/auto-rotate forces were applied straight to the van assembly. Added `lockOccupantControl(hum, locked)` (`PlatformStand = true` + `AutoRotate = false`, previous AutoRotate kept in the `VanPrevAutoRotate` Humanoid attribute). It is applied right after `setVanOccupantGhost(..., true)` in `animateIntoSeat`, `exitVanSeat` and the `SwitchSeat` handler, and released as soon as the slide weld is destroyed (before `sitInSeat` for entry).
- **Studio Paths Modified/Created:** `Workspace.DeliveryVan.VanDrive` (modified).
- **New Dependencies:** Humanoid attribute `VanPrevAutoRotate` (temporary). No new remotes, tags or DataStore keys.
- **Next Steps / Known Issues:**
  - `loadstring(Source)` passes. **Not Play-tested** (Studio would not leave Play mode at first; please test by holding WASD/Space while exiting, standing up from the rear bench and pressing [C]). If the van still moves, the next suspect is the moment collisions return after the slide.
  - Input is ignored for ~0.7-0.8s during each transition. Remember to **Commit Drafts** in Team Create.

---

## 2026-11-21  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - **Slightly Softer VHS Overlay (`AtmosphereCameraController`):**
    - Nudged the VHS overlay just slightly softer while preserving the exact VHS aesthetic and monster-threat scaling (`VHSStaticSnow`: `0.966` calm ↁE`~0.905` threat, `VHSScanlines`: `0.976`, `VHSTrackingBar`: `0.985` calm ↁE`~0.925` threat, zero `REC`/timestamp text).
  - **Bigger Outdoors Camera Lens Droplets + Heavy Chaser Surge (`RainController`):**
    - Expanded the outdoors-only refractive `Glass` camera droplet pool from `15` ↁE**`38`** with larger, crisper water beads (`TargetScale = 0.072..0.135`, `Transparency = 0.74`, `Reflectance = 0.25`, dynamic downward teardrop elongation as they slide).
    - Calm light drizzle maintains a moderate ~`10 E4` active droplets, surging rapidly to **`32 E8`** fast-spawning droplets whenever `DeliveryVan:GetAttribute("ChaseActive") == true` outdoors (still strictly **0** inside `DeliveryVan`, Factory, or under roofs).
  - **Much Louder Chaser Storm Rain Audio (`RainController`):**
    - Kept calm drizzle balanced while dramatically cranking up active Chaser storm audio: outdoors `HeavyStormLoop` up to **`2.20`** + `StormWashLoop` up to **`1.40`**; muffled inside `DeliveryVan` `InteriorMuffledLoop` up to **`1.85`** + muffled `HeavyStormLoop` (`1.25`) & `StormWashLoop` (`0.80`) with punchier **`+6.0 dB`** low-end roof-drum rumble.
  - **1st-Person Seated Van Window Rain Droplets (`RainController`):**
    - Added client-only `SurfaceGui` glossy rain droplet layers (`PlayerGui.VanWindowRain`) adorned to the interior faces of `DeliveryVan`'s 6 existing `Glass` panes (`Cab.Windshield` pool `112`, `Cab.SideGlassL/R` `76` each, `SlidingDoor.DoorWindow` `32`, `RearDoors.RearWindowL/R` `26` each)  Ezero new parts, welds, or physics impact, and naturally hidden behind Window Monster blinds when pulled up.
    - **Strict visibility rule:** Enabled **only** when seated in a van seat **and** in 1st person (`isSeatedFirstPerson`); immediately disabled when on foot, zoomed into 3rd person, or holding `[V]` chase cam, and zero droplets spawn when parked under the Factory roof.
    - **Sightline weighting & airflow physics:** Keeps `Cab.Windshield`'s central driving sightline clear while densely beading the windshield edges, top perimeter, and side windows; droplets trickle downward when parked, streak upward/outward on the windshield and diagonally backward on side windows as van speed climbs, and pelt heavily during Chaser storms.
- **Studio Paths Modified/Created:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.AtmosphereCameraController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.RainController` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:** Client `PlayerGui.VanWindowRain` (`Folder` of 6 client-only `SurfaceGui` layers on existing `DeliveryVan` glass panes).
- **Next Steps / Known Issues:** Verified live in Play mode across all scenarios: Factory interior (`Snow = 0.966`, `Scan = 0.976`, `Bar = 0.985`, `Lens = 0`, all 6 van windows `0` drops under Factory roof), outdoors on foot (`11 E2` calm lens drops ↁE`38` Chaser storm drops `maxS = 0.139`, `HeavyStormLoop = 2.20`, `StormWashLoop = 1.40`, verified via `Outdoor_Storm_LensDrops_v2`), in-cab 1st-person highway drizzle (`Lens = 0`, `Windshield = 59` with `center = 1 / edge+top = 45`, `SideGlassL/R = 39/41`, verified via `InCab_Final_Drizzle`), in-cab 1st-person Chaser storm (`Lens = 0`, `InteriorMuffledLoop = 1.85`, `HeavyStormLoop = 1.25`, `StormWashLoop = 0.80`, `LowGain = +6.0 dB`, `Windshield = 111`, `SideGlassL/R = 73/74`, verified via `InCab_Final_Storm`), and `[V]` 3rd-person chase cam (all 6 `VanWindowRain` `SurfaceGui`s immediately `Enabled = false`), with zero console errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create (`AtmosphereCameraController`, `RainController`).


---

## 2026-11-21  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - Modeled **15 high-detail low-poly forest & roadside horror decoration props** in Blender (`Assets/Props/ForestProps.blend`, scaled at `1 stud = 0.28 m`, grounded cleanly at `Z = 0`, single-primitive `MeshPart`-ready geometry per prop) sharing one newly baked `1024ÁE024` procedural weathered 4ÁE texture atlas (`Assets/Props/HorrorKit_ForestPropsAtlas.png`  Edark wet granite, mossy stone, pitted headstone masonry, charred ash, ridged bark, weathered timber planks, rotting heartwood rings, pale shelf fungi/rope, dead thorny bramble, heavy rusted steel, peeling faded car paint, battered oil-drum crimson, faded yellow hazard sign, road-marker reflector stripe, treaded muddied rubber, and shattered dark glass):
    - **Forest Floor & Ground Clutter:** `Prop_Boulder_Mossy` (260 tris), `Prop_RockCluster_Small` (480 tris), `Prop_FallenLog_Rotted` (392 tris, hollow splintered ends + shelf fungi), `Prop_TreeStump_Old` (478 tris, 5 buttress roots + hollow jagged top + bracket fungi), `Prop_BrambleBush_Dead` (1,300 tris, 18 arching thorny canes + dead fronds).
    - **Creepy Backwoods Landmarks:** `Prop_AbandonedWell` (3,296 tris, 4 individual cobblestone courses, missing cap slab, rotted gable roof, windlass & hanging rope), `Prop_OldGravestones` (656 tris, arched headstone, crooked stone cross, broken tablet, rusted iron fence), `Prop_WoodsTotem` (640 tris, stone cairn, lashed crossed branches, twig wreath, 3 hanging stick effigies), `Prop_AbandonedCampfire` (704 tris, 11-stone ring, charred logs, snapped tripod, tipped kettle, fallen lantern, sit log), `Prop_HuntingBlind_Rotted` (936 tris, tilted elevated wooden deer-blind on cross-braced stilts, crooked ladder with missing rung, slatted walls & sagging roof).
    - **Roadside & Yard Dressing:** `Prop_WarningSign_Rusted` (120 tris, bent post + tilted yellow diamond hazard sign), `Prop_RoadMarker_Post` (140 tris, beveled post + white/red reflector collar), `Prop_RustedBarrels` (1,228 tris, 3 ribbed dented 55-gal steel drums + oil spill & chock), `Prop_CarWreck_Rusted` (1,700 tris, slumped 70s/80s abandoned sedan with flush A/B/C pillars, popped ajar hood, 3 wheels + missing front-right wheel on exposed rusted drum), `Prop_ScrapTires_Pallet` (1,068 tris, slatted pallet, smashed crate, 3 treaded tires, cinderblock & pipe).
  - Exported all 15 single-primitive textured meshes into `Assets/Props/ForestProps.glb` (`2.2 MB`) and visually verified every prop in Blender via `look` (catching and fixing `Prop_CarWreck_Rusted`'s pillar alignment before final export).
- **Repository Files Added/Modified:**
  - `Assets/Props/ForestProps.blend` (created)
  - `Assets/Props/ForestProps.glb` (created)
  - `Assets/Props/HorrorKit_ForestPropsAtlas.png` (created)
  - `DEVLOG.md` (modified)
- **Next Steps / Known Issues:** Studio MCP `open_cloud_invoke` requires `Assets/Props` to be added to **Assistant Settings ↁEMCP Permissions** (or a 1-click `Ctrl+M` Import 3D of `ForestProps.glb` in Roblox Studio). Once imported into Studio, scale exact `1/0.28×`, anchor, organize in `Workspace.MapModels.HorrorKit_Props`, and verify visually.


### Follow-up same date  EFull 2048ÁE048 PBR & Hero-Detail Overhaul of All 15 Forest Props
- **Summary of Changes:**
  - Upgraded the shared texture pipeline to a **2048ÁE048 3-map glTF PBR Atlas** (`HorrorKit_ForestPropsAtlas.png` Albedo, `HorrorKit_ForestProps_Normal.png` Sobel tangent-space Normal Map, and `HorrorKit_ForestProps_ORM.png` packed AO + Roughness + Metallic) featuring crisp hand-crafted horror graphics: bold black `!` diamond hazard warning sign with bullet dents, carved gravestone cross & epitaph tablet, stenciled white/crimson oil-drum bands with oil drips, weathered 1970s faded teal-blue car paint with rust streaks, spiderweb-cracked auto glass, plank seams with rusted nail heads, and prismatic red/white reflector collars.
  - Massively upgraded geometry & storytelling craft across all 15 props (`Assets/Props/ForestProps.blend` & `Assets/Props/ForestProps.glb`):
    - **Row 1 (Forest Floor):** Stratified overhanging `Prop_Boulder_Mossy` (draped dead root + fern tufts), 8-rock `Prop_RockCluster_Small` (woodland mushrooms + ferns), deep hollow-tunnel `Prop_FallenLog_Rotted` (curled peeling bark + 8 shelf fungi + mushrooms), 7-root `Prop_TreeStump_Old` with an **embedded rusted logging axe** in the stump top, and dense 24-cane `Prop_BrambleBush_Dead` with thorn barbs & 16 multi-segment fern fronds.
    - **Row 2 (Haunted Landmarks):** `Prop_AbandonedWell` (layered cedar roof shakes, dangling vines, iron ratchet wheel & **hanging iron-banded wooden bucket**), `Prop_OldGravestones` (carved cross/epitaph front tablet, Celtic ring-cross, spear fence & memorial lantern), `Prop_WoodsTotem` (double twig wreath, **sculpted bleached deer-skull with branching antlers** & 5 hanging charms), `Prop_AbandonedCampfire` (3-pole tripod with rusted iron chain & **hanging cast-iron cauldron**, coffee mug & caged lantern on stump), `Prop_HuntingBlind_Rotted` (iron gusset brackets, **crooked hanging hinged window shutter**, interior bench, ladder handrail + broken dangling rung, rusted corrugated tin/plank roof & crate underneath).
    - **Row 3 (Roadside & Yard):** Flanged U-channel `Prop_WarningSign_Rusted` with painted `!` diamond sign, chipped-concrete `Prop_RoadMarker_Post` with exposed rebar stubs & recessed reflector box, `Prop_RustedBarrels` with **rotary hand-crank transfer pump**, hero `Prop_CarWreck_Rusted` (**real hollow open cabin**, dashboard, **steering wheel & seats visible inside**, spiderweb **shattered glass shards**, popped hood with V8 engine/radiator underneath, quad round headlights, hanging side mirror & missing front-right wheel propped on a **hollow dual-hole cinderblock**), and `Prop_ScrapTires_Pallet` (iron-bracket crate, **vintage red fuel jerrycan**, 4 tires & twin hollow cinderblocks).
  - Caught and fixed two visual defects via Blender `look` inspection (Blender 5.3 `colorspace_settings` buffer clear and `bmesh.ops.bevel` replaced-face UV loss) before final export (`12.5 MB` full-PBR `ForestProps.glb`).
- **Repository Files Added/Modified:**
  - `Assets/Props/ForestProps.blend`, `Assets/Props/ForestProps.glb`, `Assets/Props/HorrorKit_ForestPropsAtlas.png` (updated)
  - `Assets/Props/HorrorKit_ForestProps_Normal.png`, `Assets/Props/HorrorKit_ForestProps_ORM.png` (created)
  - `DEVLOG.md` (modified)


### Follow-up same date  EImported & Organized All 15 Full-PBR Forest Props in Roblox Studio
- **Summary of Changes:**
  - Optimized the 3 shared PBR maps to Roblox's native `1024ÁE024` cap and split exports into 3 fast 5-prop packs (`ForestProps_Pack1_Ground.glb`, `ForestProps_Pack2_Landmarks.glb`, `ForestProps_Pack3_Roadside.glb`, `~1 MB` each) to resolve Studio's `HTTP StatusCode: -1 Request timed out` upload error.
  - Scaled all 15 imported `MeshPart`s exact `1 / 0.28×` to match Roblox stud scale, anchored, configured collision (`CanCollide = false` on `Prop_BrambleBush_Dead`, `PreciseConvexDecomposition` on hero props `Prop_CarWreck_Rusted`, `Prop_AbandonedWell`, `Prop_OldGravestones`, `Prop_HuntingBlind_Rotted`, `Prop_FallenLog_Rotted`, `Prop_TreeStump_Old`), removed empty `Scene` wrappers, arranged them in a clean 3ÁE showroom grounded at `Y = 0.20` inside `Workspace.MapModels.HorrorKit_Props`, and mirrored all 15 into `ReplicatedStorage.Assets.MapModels.HorrorKit_Props`.
  - Visually verified all 15 props in Roblox Studio (`ForestProps_Studio_DayOverview`, `ForestProps_Studio_DayHero`) with full 4-map PBR `SurfaceAppearance` rendering cleanly and midnight horror `Lighting` restored.
- **Studio Paths Created (both `Workspace.MapModels.HorrorKit_Props` & `ReplicatedStorage.Assets.MapModels.HorrorKit_Props`):**
  - `Prop_Boulder_Mossy` (`rbxassetid://114354042048909`), `Prop_RockCluster_Small` (`rbxassetid://139663193113213`), `Prop_FallenLog_Rotted` (`rbxassetid://119196068687405`), `Prop_TreeStump_Old` (`rbxassetid://112641597933513`), `Prop_BrambleBush_Dead` (`rbxassetid://80877015223738`)
  - `Prop_AbandonedWell` (`rbxassetid://90015852430222`), `Prop_OldGravestones` (`rbxassetid://84035641808634`), `Prop_WoodsTotem` (`rbxassetid://123608712818304`), `Prop_AbandonedCampfire` (`rbxassetid://77688221244201`), `Prop_HuntingBlind_Rotted` (`rbxassetid://133686692987559`)
  - `Prop_WarningSign_Rusted` (`rbxassetid://94033745012004`), `Prop_RoadMarker_Post` (`rbxassetid://107565330190286`), `Prop_RustedBarrels` (`rbxassetid://89737716135134`), `Prop_CarWreck_Rusted` (`rbxassetid://137962507090541`), `Prop_ScrapTires_Pallet` (`rbxassetid://119729021272620`)
- **Shared PBR `SurfaceAppearance` Textures (all 15 props share one single set!):**
  - `ColorMap`: `rbxassetid://72703756900554`
  - `NormalMap`: `rbxassetid://79916903243852`
  - `RoughnessMap`: `rbxassetid://128184551029044`
  - `MetalnessMap`: `rbxassetid://112128820888656`
- **Next Steps / Known Issues:** Procedural chunk placement (`ChunkBuilder`) has NOT been wired to spawn these new props yet  Eready whenever requested! Remember to grant the group experience permission to use these 15 personal-account mesh assets + 4 shared PBR texture IDs in Creator Dashboard before publishing.


---

## 2026-11-21  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - Wired all **15 new full-PBR forest & roadside horror props** into **`ServerStorage.Modules.ChunkBuilder`** (100% object-pooled with `SurfaceAppearance` preserved and `templateBaseSize` restored on reuse):
    - **On-Road Hazards (`Prop_CarWreck_Rusted` & `Prop_RustedBarrels`) on Main Roads & Sidepath Roads (`BuildRoadChunk`):** Spawns solid crashed cars (`58%`, occasionally paired with tumbled barrels off the shoulder) and barrel clusters (`42%`) on straight/cracked/damaged road cells (`14%` on main roads, `24%` on `IsBranch` sidepaths; skipped on `Gz < 2`, bridges, intersections, delivery house cells, and depot driveways). Always hugs one outer lane (`±14.5 E0` studs off centerline) so `>= 28` studs of unobstructed asphalt remain for clean high-speed swerving.
    - **Roadside Shoulders, Pull-Off Bays & Yards (`BuildRoadChunk`):** Places non-collidable `Prop_WarningSign_Rusted` (facing approaching traffic), `Prop_RoadMarker_Post`, and shoulder `Prop_ScrapTires_Pallet` / `Prop_RustedBarrels`; fills `Road_PulloffBay` pockets with solid `Prop_CarWreck_Rusted` / `Prop_RustedBarrels` / `Prop_ScrapTires_Pallet`; and mixes `Prop_ScrapTires_Pallet` / `Prop_RustedBarrels` into house yards clear of `DropoffPad`s.
    - **Rare Creepy Backwoods Clearings (`BuildForestChunk`):** Spawns `Prop_AbandonedWell`, `Prop_OldGravestones`, `Prop_WoodsTotem`, `Prop_AbandonedCampfire`, and `Prop_HuntingBlind_Rotted` in Ring 1 (`22%`) and Ring 2 (`18%`) forest chunks BEFORE tree placement, reserving a `17`-stud tree-free clearing ring (zero tree clipping!) framed with 1 E edge brambles/rock clusters and orienting hunting blinds/gravestones toward the nearest road.
    - **Forest Floor Clutter (`BuildForestChunk`):** Scatters `Prop_Boulder_Mossy`, `Prop_RockCluster_Small`, `Prop_FallenLog_Rotted`, `Prop_TreeStump_Old`, and `Prop_BrambleBush_Dead` across forest chunks (`2 E` Ring 1, `2 E` Ring 2, `1 E` Ring 3, `0 E` Ring 4, `0.88 E.18×` scale variety, `>= 9` studs from tree trunks; shadows disabled on Rings 3 E & small clutter for smooth FPS; boulders/logs/stumps solid in deeper woods `>= 62` studs from road while brambles stay non-collidable).
- **Studio Paths Modified:**
  - `ServerStorage.Modules.ChunkBuilder` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:** None (uses existing `ChunkBuilder` pooling and templates in `ReplicatedStorage.Assets.MapModels.HorrorKit_Props`).
- **Next Steps / Known Issues:** Verified live in Play mode across ~30 streamed road cells and surrounding forest rings: **`15/15` new prop types** spawned cleanly (`312` new props right at spawn; across road sweep: `17` wells, `12` gravestones, `8` totems, `9` campfires, `3` hunting blinds, `14` warning signs, `34` markers, `20` pallets, `17` road/sidepath barrel clusters, `2` on-road car wrecks including sidepath `Road_-1_20` paired with barrels, and hundreds of boulders/rocks/logs/stumps/brambles), **`TreeClips = 0`** across all clearings, visually confirmed live on-road `Prop_CarWreck_Rusted` in van headlights (`Live_OnRoad_CarWreck_Headlights`), and zero console errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create (`ChunkBuilder`).


### Follow-up same date  EPulled Forest & Landmark Decorations Much Closer to Roads and Sidepaths
- **Summary of Changes (`ServerStorage.Modules.ChunkBuilder`):**
  - **Immediate Roadside Verge Clutter (`BuildRoadChunk`):** Added `1 E` forest floor props per free shoulder side (`Prop_Boulder_Mossy`, `Prop_RockCluster_Small`, `Prop_FallenLog_Rotted`, `Prop_TreeStump_Old`, `Prop_BrambleBush_Dead`) right along the grassy road verge (`±36.5 E7` studs off centerline, non-collidable so the van never snags), boosted roadside signs/markers/barrels/pallets, and added roadside creepy treeline landmarks (`16%` main roads, `22%` `IsBranch` sidepaths) at `±38.5 E8.5` studs facing the road (`Prop_WoodsTotem`, `Prop_AbandonedCampfire`, `Prop_OldGravestones`, `Prop_AbandonedWell`, `Prop_HuntingBlind_Rotted`).
  - **Road-Edge Biased Ring 1 Clearings & Clutter (`BuildForestChunk`):** Added `sampleForestPos(halfSpan, roadPullBias)` so Ring 1 forest clearings (`36%` chance, `extraPad = 8`, `bias = 0.85`) and Ring 1 floor clutter (`4 E` per chunk, `bias = 0.72`) cluster right along the road-facing treeline (`~50 E5` studs from road center inside headlight & fog range) while keeping Ring 3 E lighter (`1` / `0 E`) for smooth FPS.
- **Verification:** Verified live in Play mode: **`153`** new props within `85` studs of the road right at spawn (`30` immediate road-verge floor props, roadside treeline landmarks, `6` signs/markers, `26` total clearings with `0` tree clips, zero console errors). Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create (`ChunkBuilder`).


### Follow-up same date  EMore Frequent & Slightly Brighter Road Streetlamps
- **Summary of Changes (`ServerStorage.Modules.ChunkBuilder`):**
  - Increased streetlamp spawn frequency on straight/cracked/damaged/pull-off road cells from every 2 cells (`SpineIndex % 2 == 0`, same side only) to **~78% of road cells** (guaranteed on even cells + `58%` on odd cells, alternating left/right via `(Gx + Gz) % 2` with fallback to the opposite shoulder if blocked by a pull-off bay or depot driveway), and added an outer-bend streetlamp on `Turn90` cells.
  - Gently boosted streetlamp illumination from `Range = 55, Brightness = 1.3 E.4` to **`Range = 60, Brightness = 2.10 E.25`** so warm sodium-amber pools clearly reveal the wet highway and roadside props ahead even without relying solely on van headlights.
- **Verification:** Verified live in Play mode (`10` streetlamps across `26` streamed road chunks alternating `7` left / `3` right, `Brightness = 2.10..2.25`, `Range = 60`, confirmed clear warm asphalt pools with van headlights turned OFF via `Streetlamps_NoHeadlights_View`, zero console errors). Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create (`ChunkBuilder`).


---

## 2026-11-21  Ejusthyne1205 (via Antigravity)
- **Summary of Changes:**
  - Built a canonical Roblox **R6 character rig & armature** in Blender (`Assets/Animations/R6_Locomotion.blend`, exact `1 stud = 0.28 m` proportions, exact Motor6D pivot positions for `HumanoidRootPart -> Torso -> Head / Left Arm / Right Arm / Left Leg / Right Leg`) and crafted two high-quality seamless looping 30 FPS R6 locomotion animations:
    - **`R6_Walk` (`32` frames / `1.07s` seamless loop):** Standard cautious horror walk  Esubtle `~4.8°` forward lean, double-frequency bob + hip sway, `±6.8°` opposing torso counter-twist, pendulum-lagging arms with cautious inward guard posture, and stabilized level head.
    - **`R6_Run` (`18` frames / `0.60s` seamless loop):** Panicked horror survival sprint  Eaggressive `~20.5°` forward lean (`+3.8°` push-off drive), high explosive bounce (`0.43`-stud arc), wide `+56°/-52°` stride, urgent fast pumping arms tucked inward across the chest, strong `±15.2°` upper-body counter-rotation, and upward counter-pitched head staring straight ahead.
  - Visually verified both full-cycle frame strips in Blender via `look` (`mode: "frames"`), exported `Assets/Animations/R6_Walk.fbx`, `Assets/Animations/R6_Run.fbx`, and `Assets/Animations/R6_Locomotion_Keyframes.json`.
  - Generated exact 1:1 30 FPS Roblox R6 `KeyframeSequence`s (`R6_Walk` and `R6_Run`, mathematically conjugated through canonical R6 `Motor6D.C0` rotations) inside **`ReplicatedStorage.Assets.Animations`** AND attached them to a ready-to-preview R6 dummy rig at **`ServerStorage.R6_AnimationRig.AnimSaves`** (verified exact forward lean `TorsoUpZ = -0.361`, level `HeadUpZ = -0.050`, opposing arm/leg drive `RFootZ = -1.20 / LFootZ = +2.27 / LHandZ = -1.02 / RHandZ = +0.54`).
- **Studio Paths Created:**
  - `ReplicatedStorage.Assets.Animations.R6_Walk` (`KeyframeSequence`, 33 keyframes, `Loop = true`)
  - `ReplicatedStorage.Assets.Animations.R6_Run` (`KeyframeSequence`, 19 keyframes, `Loop = true`)
  - `ServerStorage.R6_AnimationRig` (canonical R6 preview rig with `AnimSaves/R6_Walk` & `AnimSaves/R6_Run`)
- **Repository Files Added/Modified:**
  - `Assets/Animations/R6_Locomotion.blend`, `Assets/Animations/R6_Walk.fbx`, `Assets/Animations/R6_Run.fbx`, `Assets/Animations/R6_Locomotion_Keyframes.json` (created)
  - `DEVLOG.md` (modified)
- **Next Steps:** Ready to preview in Blender (Spacebar) or Roblox Studio Animation Editor (drag `ServerStorage.R6_AnimationRig` into Workspace briefly to publish `R6_Walk` and `R6_Run` to Roblox), then build the advanced sprinting system!

### Follow-up same date  EAdvanced Sprinting, Stamina Management & Exhaustion System (`justhyne1205 (via Antigravity)`)
- **Summary of Changes:**
  - Built a full server-authoritative **Advanced Sprinting, Stamina & Exhaustion System** (`SprintService` + `SprintController`), reading all shared tuning from `ReplicatedStorage.Shared.Config.Sprint`:
    - **Stamina Drain & Regeneration (`SprintService`):** Drains `18/s` while actively sprinting and moving on foot (`flatSpeed >= 4` studs/s  Eholding Shift while standing still or running into a wall drains zero stamina), `1.25×` drain and `0.92×` speed while carrying a delivery box (`CarryingPackage`), and `-5` stamina per jump (`Humanoid.Jumping`). Regenerates after a `1.2s` delay (`14/s` walking, `1.5×` resting bonus = `21/s` when standing still or seated inside `DeliveryVan`). Smooth `Acceleration`/`Deceleration` WalkSpeed ramping (`16` walk ↁE`24.8` sprint) that respects `PersonalUpgradeSpeed` (`ShopService`), `AdminWalkSpeed`, and `AdminFly`.
    - **Exhaustion Penalty (0 Stamina):** Hitting `0` stamina triggers `IsExhausted = true`  Eforces sprint off, drops WalkSpeed to `0.72×` (`~11.52` studs/s), imposes a `2.0s` winded recovery delay (`ExhaustedRegenDelay`) and `0.6×` slower initial breath recovery, and **locks sprinting until stamina recovers past `35%`** (`ExhaustionRecoverAt`), encouraging players to manage stamina instead of burning it to zero.
    - **Dark Horror Stamina Bar HUD (`PlayerGui.SprintStaminaGui`):** Positioned bottom-center cleanly above Roblox's hotbar (`UDim2.new(0.5, 0, 1, -104)`), strictly hidden while seated in `DeliveryVan` or dead, and auto-fades out smoothly after `1.5s` when full & idle. Includes 60+ FPS client smoothing, trailing drain ghost bar, dynamic states (ice-white `STAMINA`/`SPRINTING` ↁEamber `LOW STAMINA` ↁEpulsing crimson `EXHAUSTED  ECATCH YOUR BREATH` with dark red container glow), visible `35%` recovery threshold tick mark, and horizontal HUD shake + tired breath cue when trying to sprint while exhausted.
    - **Blender R6 `R6_Walk` & `R6_Run` Co-op Animation Driver:** `SprintController` loads `ReplicatedStorage.Assets.Animations.R6_Walk` and `R6_Run` directly and blends `Motor6D.Transform` smoothly on `RunService.Stepped` for **all** on-foot R6 players (local + co-op friends, zero asset-permission 403s), adding a subtle weary forward droop while walking exhausted, yielding arms cleanly to `CarryAnimController` when carrying a package, and yielding completely to `VanAnimController` when seated.
    - **Unified Camera & Horror Audio Feel (`AtmosphereCameraController` + `SprintController`):** Smooth `+8°` sprint FOV push, `-3°` exhausted tunnel-vision FOV tighten, punchier panicked sprint head-bob, rhythmic dark-edge exhaustion vignette pulse, and official Roblox-licensed audio (`APMOfficial` `HEARTBEAT 02 96BPM` `rbxassetid://9043365842` + `ProSoundEffects` `Breath Exhale 20 (SFX)` `rbxassetid://9113586280`).
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.Config.Sprint` (modified  Etuned `ExhaustedSpeedMultiplier = 0.72`, `ReplicationRate = 12`, added `ExhaustedFovDrop = -3`)
  - `ReplicatedStorage.Shared.NetDefs` (modified  Eadded `SprintInput` C2S remote)
  - `ServerScriptService.Server.Services.SprintService` (created)
  - `ServerScriptService.Server.Core.ServiceList` (modified  Eregistered `SprintService`)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.SprintController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified  Eregistered `SprintController`)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.AtmosphereCameraController` (modified  Eintegrated on-foot sprint FOV, sprint bob, and exhaustion vignette pulse)
- **New Dependencies:**
  - Remote (`NetDefs`): `SprintInput` (C2S: `holding: boolean`, `RateLimitPerSec = 16`, `MinInterval = 0.04`).
  - Replicated Player Attributes: `Stamina`, `MaxStamina`, `IsSprinting`, `IsExhausted`, `ExhaustionRecoverAt`.
  - Official Roblox Audio Assets: `rbxassetid://9043365842` (APMOfficial Heartbeat), `rbxassetid://9113586280` (ProSoundEffects Breath Exhale).
- **Verification:** Verified live in Play mode: idle+Shift drains `0` stamina; jump deducts `-5` stamina (`100 ↁE95`); sprinting ramps to `WalkSpeed = 24.80`, `FOV = 78.0°`, `RootJoint` leans `22.0°` (`R6_Run`), HUD displays `SPRINTING`; hitting `0` triggers `IsExhausted = true`, locks sprint (`blocked = true`), slows `WalkSpeed = 11.52`, tightens `FOV = 67.6°`, HUD switches to pulsing crimson `EXHAUSTED  ECATCH YOUR BREATH` (`0% / 35%`); recovering past `35%` clears `IsExhausted = false`, restores `WalkSpeed = 16.00`, and resumes sprinting cleanly (`peakWS = 24.80`) with **zero console errors**. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create!

### Follow-up same date  EComplete Retro-Amber CRT / Automotive Terminal 2D UI Overhaul (`justhyne1205 (via Antigravity)`)
- **Summary of Changes:**
  - Created a centralized `--!strict` design system at **`ReplicatedStorage.Shared.UITheme`** matching the reference video's obsidian-and-amber retro automotive terminal aesthetic: razor-sharp `0px` rectangular frames with mitered tangerine-amber `UIStroke` borders (`RGB(255, 146, 38)`), deep obsidian backdrops (`RGB(10, 9, 8)`), crimson vertical status indicator blocks (`RGB(232, 52, 44)`), uppercase `RobotoMono` typography, `>> CHEVRON <<` brackets, solid-amber inverted primary/hover buttons with jet-black text, flat sharp rectangular progress bars & upgrade pips, and subtle ProSoundEffects mechanical click/hover audio (`rbxassetid://9114480271`).
  - Overhauled every 2D on-screen UI across the game while preserving 100% of existing behavior:
    - **`ShiftHUD` (`ShiftController`):** Top status bar with crimson status pip & amber frame, dim-amber objective strip, inverted solid-amber `>> START SHIFT #N <<` / outlined `>> READY <<` & `>> RIGHT VAN <<` buttons with hover inversion, and framed toast notification banner.
    - **`SprintStaminaGui` (`SprintController`):** Sharp flat amber stamina gauge with vertical leading slider thumb, `35%` recovery notch, trailing drain bar, crimson pulsing `>> EXHAUSTED  ECATCH YOUR BREATH` alert state, and matching sharp mobile sprint button.
    - **Shop Modals (`UpgradeShopController` / `VanUpgradeShop` & `PersonalUpgradeController` / `PersonalUpgradesGui`):** Rebuilt into `SETTINGS`-style framed obsidian-and-amber terminals with crimson title status pips, solid-amber `DONE` buttons, thin horizontal amber dividers, wrapped monospace descriptions, rectangular level pips, and solid-amber inverted `BUY` buttons. Also registered `PersonalUpgradeController` cleanly in `ControllerList` (with async `task.spawn` startup).
    - **2D Seated Van HUD (`VanController`  E2D ScreenGuis ONLY):** Restyled `VanControlsHint`, `VanSeatHint`, and `VanSpeedometer` (`>> MPH <<` + flat amber/crimson `[Q] BOOST` meter) while leaving all 3D van cab buttons, switches, dashboard gauges, tracker screen, `VanDrive`, `DashController`, and `VanAnimController` 100% untouched.
    - **Monster Alert & Defense HUDs (`DoorMonsterController`, `WindowMonsterController`, `ChaseMonsterController`, `CargoMonsterController`) & `NotificationController`:** Restyled all text alert banners, pursuit meters, and defense prompts into the unified amber/crimson terminal style while leaving all full-screen horror vignette/flash overlays, circular `[E]` prompts (`PromptUIController`), `Cmdr`, and `HorrorAtmosphereOverlay` completely untouched.
- **Studio Paths Created/Modified:**
  - `ReplicatedStorage.Shared.UITheme` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified  Eregistered `PersonalUpgradeController`)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.SprintController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.UpgradeShopController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.PersonalUpgradeController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified  E2D HUD only)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.WindowMonsterController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.CargoMonsterController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.NotificationController` (modified)
- **Verification:** Visually verified live in Play mode across 4 screenshots (`ShiftHUD` + active `SprintStaminaGui`, `VanUpgradeShop`, `PersonalUpgradesGui`, and seated `DeliveryVan` with `VanSeatHint` + `VanSpeedometer` + `ChaseBanner`), widened `VanUpgradeShop` (`640px` + wrapped descriptions) and tucked modal crimson status pips tight beside titles after visual review, re-verified cleanly with zero script errors from any UI controller, and returned Studio cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create!
- **Follow-up (Dedicated UI Hover & Click SFX):** Upgraded `ReplicatedStorage.Shared.UITheme` from the quiet clipped flashlight click to official Roblox UI audio  E**`RBLX UI Hover 01 (SFX)`** (`rbxassetid://10066931761`, `0.196s`, `Volume = 0.45`, `PlaybackSpeed = 1.12`) on hover and **`RBLX UI Select 02 (SFX)`** (`rbxassetid://10066968815`, `0.488s`, `Volume = 0.50`, `PlaybackSpeed = 1.05`) on click  Epreloaded via `ContentProvider:PreloadAsync`, played polyphonically via `SoundService:PlayLocalSound` (zero cutoff on rapid hovering), and gated cleanly to active clickable buttons (`btn.Active and variant ~= "Disabled"`). Verified live in Play mode (`IsLoaded = true`, zero console errors).

### Follow-up same date  EAdvanced Retro-Amber Terminal Polish & Fluid Button/HUD Animations (`justhyne1205 (via Antigravity)`)
- **Summary of Changes:**
  - Upgraded **`ReplicatedStorage.Shared.UITheme`** into a full animation & high-detail automotive terminal UI toolkit (fast, fluid `Quint.Out` / organic sinusoidal motion  Enever stiff/robotic):
    - **Animated Flanking Chevrons & Smooth Hover Fill Sweeps (`UITheme.WireButton`):** Every clickable button now renders independent left/right chevron labels (`>> <<` or hero `>>> <<<`) over a smooth horizontal `FillSweep` layer (`0.18s` `Quint.Out`), smoothly breathing in/out on hero & affordable primary buttons (`Start Shift`, affordable `BUY`), gliding inward on hover with subtle `UIScale` lift (`1.025 E.03×`) and soft press dip (`0.975×`). Added `UITheme.SetButtonText` & `UITheme.SetButtonAlwaysAnimate`.
    - **Advanced Terminal Framing & Components:** Added `UITheme.AddCornerBrackets` (L-shaped amber/crimson corner reticle accents), `UITheme.AddPanelDepth` (subtle CRT vertical sheen), `UITheme.AddHeaderStrip` (signature solid-amber/crimson mini top title strips with inverted jet-black labels matching the reference video's `LEVEL 14` & `CONTRACTS` cards), `UITheme.AddCalibrationTicks` (`25% / 50% / 75%` hairline gauge ticks), softly pulsing CRT crimson status cursors (`AddStatusPip`), `UITheme.PlayModalOpen` (`0.22s` `Quint.Out` scale-in + backdrop fade), `UITheme.WireRowHover` (smooth row border/fill glow), and `UITheme.AddAlertChevrons` (pulsing `>>> <<<` monster danger chevrons).
  - Applied across every 2D HUD & modal while preserving 100% of existing logic (including teammate's new `VanUpgradesGui` lift-pad docking check, 3D `UpgradeAttachments`, stat preview deltas, and CRT scanlines/phosphor sweep  Ecleanly unified into the retro-amber palette!):
    - **`ShiftController` (`ShiftHUD`):** Rebuilt top bar into a solid-amber header strip (`>> GRAVEYARD EXPRESS // DISPATCH` | `SHIFT #N` + blinking red pip) above **4 compartmentalized bordered telemetry cells** (`STOPS`, `TIME`, `CARGO`, `CASH`), corner brackets, hero animated `>>> START SHIFT #N <<<` & `>> RIGHT VAN <<` buttons, and animated slide-in toasts.
    - **`SprintController` (`SprintStaminaGui`):** Upgraded to a `328ÁE8` corner-bracketed card with solid-amber (or pulsing crimson when exhausted) mini header strip + calibrated `25%/50%/75%` gauge ticks + vertical slider thumb & `35%` recovery notch.
    - **`UpgradeShopController` (`VanUpgradesGui`) & `PersonalUpgradeController` (`PersonalUpgradesGui`):** Unified retro-amber CRT styling with corner brackets, blinking red title cursor, smooth `Quint.Out` modal open transition, hovered row amber border glow, and animated `>> <<` buttons.
    - **`VanController` (2D HUD ONLY):** Upgraded `VanSpeedometer` with solid-amber `>> TELEMETRY` header strip, blinking red pip, corner brackets, calibrated `[Q] BOOST` bar + vertical slider thumb, and corner-bracketed `VanSeatHint`.
    - **Monster Alert Banners (`ChaseMonsterController`, `DoorMonsterController`, `WindowMonsterController`, `CargoMonsterController`):** Upgraded `ChaseBanner` with solid crimson `>> CRITICAL THREAT // PURSUIT` header strip, calibrated proximity bar, corner brackets, and smoothly pulsing `>>> <<<` warning chevrons across all monster alert boxes.
  - Left 100% untouched: all 3D van buttons/dashboard/tracker screens, `VanDrive`, `DashController`, `VanAnimController`, circular `[E]` prompts (`PromptUIController`), `Cmdr`, and `HorrorAtmosphereOverlay`.
- **Verification:** Verified live in Play mode across 3 screenshots (`ShiftHUD` compartmentalized telemetry + animated `StartNextShiftBtn` `LeftArrow` range `[8..11]` confirmed moving smoothly, `VanUpgradesGui` retro-amber CRT modal with scanlines & animated buttons, and seated `DeliveryVan` with `VanSpeedometer` + `VanSeatHint` + `ChaseBanner`), fixed `TelemetryCells` `SortOrder = LayoutOrder` (`STOPS | TIME | CARGO | CASH`), confirmed **zero console errors**, and returned Studio cleanly to `Edit` mode. Remember to **Commit Drafts** in Team Create!
- **Follow-up (ChaseBanner Keybind Fix):** Updated `ChaseMonsterController` `ChaseBanner` subtitle from `"HOLD [V] LOOK BACK"` to `"HOLD [ALT] LOOK BACK  |  [Q] BOOST  |  [H] HORN FLINCH"` to match the actual look-back control, and widened `ChaseBanner` (`520 ↁE580px`) with `TextScaled` + `UITextSizeConstraint(10..14)` on `Title` so long distance messages never clip against the `>>> <<<` chevrons.

### Follow-up same date  EUpgraded Exterior Rain (Dynamic Floor Puddles, Ground Ripples, Swirling Gusts) & True 3D Refractive Glass Van Window Droplets (`justhyne1205 (via Antigravity)`)
- **Summary of Changes (`StarterPlayer.StarterPlayerScripts.Client.Controllers.RainController`):**
  - **Dynamic Glossy Floor Puddles (`GroundPuddles`, `28` pooled reflective `Glass` discs):** Raycasts strictly onto open-sky outdoor ground/road/grass surfaces (`Normal.Y >= 0.88`, verified clear sky overhead, never inside `DeliveryVan` or under roofs). Each puddle smoothly spreads in (`FadeIn = 0.65 E.05s`), gleams with high `Reflectance = 0.84` catching streetlamps/headlights/flashlight while pulsing `2` live expanding concentric raindrop ripples across its surface, smoothly shrinks & evaporates (`FadeOut = 0.85 E.25s`), and triggers a crisp **footstep/sprint water-splash burst** (`PuddleFootSplash`) + ripple whenever the player steps across an active puddle on foot.
  - **Crisp Surface-Raycasted Ground Ripples & Crown Micro-Splashes (`GroundRipples`, `34` pool):** Replaced blurry floating `smoke_main` ground puffs with crisp flat expanding water-impact rings hitting real outdoor ground heights + arcing glistening `CrownSplashFlecks` micro-droplets.
  - **Sharper Multi-Layer Rain Needles + Live Swirling Wind Gusts + Close On-Foot Halo:** Added `OnFootCloseRain` (strictly disabled inside `DeliveryVan` or under roofs) closing the rain-free gap around on-foot players, added subtle `LowAsphaltSpray` mist skimming the wet highway, upgraded all 8 curtains to brighter moonlit silver-blue needles (`LightEmission = 0.68`, `Squash = 3.8 E.2`), and replaced static rain acceleration with live organic swirling wind gusts that intensify during Chaser storms (no thunder/lightning added, per user request).
  - **True 3D Refractive `Glass` Van Window Droplets + Wet Micro-Trails (`VanWindowDrops3D`):** Replaced the flat 2D `SurfaceGui` window circles (`VanWindowRain`) with **`202` pooled true 3D flattened `Glass` beads + `72` pooled shrinking wet-wake micro-trail beads** parented strictly under `CurrentCamera.RainSystem.VanWindowDrops3D` (zero parts/welds on `DeliveryVan`, moved in one native `workspace:BulkMoveTo` call per frame). Placed flush on the interior-facing glass surface so the 1st-person camera refracts real headlights/streetlamps/trees through each curved 3D glass bead with stick-slip sliding, 3D teardrop elongation aligned to motion, cornering inertia, driving aerodynamics, and a clear center driving sightline. Preserved camera lens droplets (`38` pool) and 4-layer ProSoundEffects rain audio untouched.
- **Verification:** Visually verified live in Play mode across 2 screenshots (`Rain_Outdoors_V2`: `9` active glossy puddles, `8` expanding ground ripples, gleaming wind-driven rain needles slashing through flashlight & taillight cones; `Rain_Van3DGlassDroplets_V2`: `120` active 3D curved refractive `Glass` window domes + `66` wet trailing micro-beads gleaming realistically across `SideGlassL` and `Windshield` with clean center driving sightline and **zero console errors**). Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`RainController`) in Team Create!

### Follow-up same date  EToast Text Overflow Fix & Floating Waypoint Billboards Restyle (`justhyne1205 (via Antigravity)`)
- **Summary of Changes:**
  - **Toast & Button Overflow Fixes (`ShiftController`, `UITheme`):**
    - Converted `ShiftHUD.ToastFrame` from a fixed `560ÁE4` frame into an auto-sizing (`AutomaticSize = XY`, `UISizeConstraint` `340ÁE6`–`780ÁE4`) terminal card with an inner padded `ToastContent` wrapper (`PaddingLeft = 24, Right = 18, Top/Bottom = 10`) and wrapped `ToastLabel` (`AutomaticSize = XY`, `TextWrapped = true`), keeping `CornerBrackets` and the pulsing left `StatusPip` razor-flush on the outer edges while ensuring even the longest depot arrival toasts (`>> ARRIVED AT DEPOT! RESTOCK & VISIT SHOPS, THEN PRESS 'START SHIFT #3' WHEN EVERYONE IS READY!`) stay strictly inside the amber frame with balanced padding.
    - Widened `ShiftHUD.ObjectiveBar` (`610 ↁE652px` flush with `TopStatusBar`) with `TextScaled` + `UITextSizeConstraint(9..12)`.
    - Added `TextScaled` + `UITextSizeConstraint(9..textSize)` to `UITheme.WireButton` center labels so button text never overflows or collides with animated flanking `>> <<` / `>>> <<<` arrows.
  - **Floating World Waypoint Billboards Restyled (`ServerScriptService.Server.Services.ShiftService`):**
    - Overhauled both **`DepotBillboard`** (`NEXT FACTORY DEPOT / [ PULL IN TO RESTOCK ]`, `280ÁE6`) and **`StopBillboard`** (`>> DELIVERY STOP #N / <ADDRESS> / [ DELIVER HERE ]`, `268ÁE0`) from the legacy rounded green/gold `GothamBold` boxes into matching retro-amber CRT terminal cards: `4px`-inset obsidian `TerminalCard` (prevents `BillboardGui` edge clipping of borders), `2px` mitered tangerine-amber `UIStroke`, bright-amber corner reticle L-brackets, solid-amber `18px` mini header strip with crimson vertical status pip, and uppercase `RobotoMono` Bold text with `UITextSizeConstraint`.
    - Confirmed via full codebase grep that the only remaining `BillboardGui` / `GothamBold` is `PromptUIController` (circular `[E]` prompts, intentionally left untouched).
- **Studio Paths Modified:**
  - `ReplicatedStorage.Shared.UITheme` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController` (modified)
  - `ServerScriptService.Server.Services.ShiftService` (modified)
- **Verification:** Verified live in Play mode via `screen_capture` and geometry readbacks: long depot toast rendered cleanly at `ToastFrame = (613ÁE7)` containing `ToastLabel = (570ÁE2)` with `19px` right margin and flush `StatusPip`/`CornerBrackets`; `DepotBillboard` & `StopBillboard` verified live with sharp unclipped `2px` amber borders, corner reticle brackets, and solid-amber header strips; **zero game script errors** in console. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`UITheme`, `ShiftController`, `ShiftService`) in Team Create!


---

## 2026-11-21  EMiah (via Antigravity)
- **Summary of Changes:**
  - **Adaptive Eerie Horror Soundtrack & Ambient Soundscape (`StarterPlayer.StarterPlayerScripts.Client.Controllers.AudioController`):**
    - Replaced the stub `AudioController` with a full `--!strict` adaptive horror music & nocturnal soundscape controller using **100% official `APMOfficial` & `ProSoundEffects`** Creator Store audio pooled in `SoundService.GameMusicAudio` (preserving `AudioController:PlaySFX(soundName)` intact):
      - **Rotating Eerie Exploration Score:** Crossfades every `108s` (`10s` fade) between `Unsettling Atmosphere (b)` (`rbxassetid://9040209498`, `129.3s`) and `The Plot Thickens Underscore` (`rbxassetid://9044409538`, `105.7s`), softened & warmed during `Prep` at the Factory Depot and gently ducked inside the closed cab.
      - **Dark Ambient Bed & Ghostly Forest Wind:** Layered `Eerie Ambience 1 (SFX)` (`rbxassetid://9112775175`, `56.0s`) + reverb-washed `Eerie Wind Constant 1 (SFX)` (`rbxassetid://9114228774`, `36.0s`) that blooms outdoors on foot and in deeper woods while hushed in the depot/closed van.
      - **Adaptive Monster Tension / Pursuit Score:** Smoothly crossfades in `Stalking the Prey 60` (`rbxassetid://1835248722`, `62.0s`) and `Panic Attack Drone` (`rbxassetid://1835353529`, `53.3s`) driven by live threat telemetry across all 11 monsters (`ChaseActive`, `WindowThreatSide`/`WindowApproachSide`, `DoorThreatActive`, `PhantomSemiActive`, `CargoThreatActive`, `StareActive`/`StareStep`, `GremlinActive`, `HitchhikerActive`, `PorchThreatActive`, `ForestHunterActive`/`ForestHunterState`, `FogWardenActive`/`FogWardenLayer`) plus `< 35s` shift timer urgency. Mirrors `RainController`'s uncanny silence ducking when `ForestHunter` is in `"Stalk"`/`"Creep"`.
      - **Sparse Distant Eerie Stingers:** Pooled `4` preloaded reverb-washed stingers (`rbxassetid://9045758386`, `1837212740`, `1841714854`, `9120332419`) firing every `46 E8s` during quiet active stretches outside the depot.
      - **Public API:** `PlaySFX`, `SetMusicEnabled`, `IsMusicEnabled`, `SetMusicVolume`, `GetMusicVolume`, `SetTensionOverride`, `TriggerStinger`, `GetDebugState`.
  - **3D Spatial Co-op Van Driving Soundscape (`StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAudioController`):**
    - Created and registered `VanAudioController` in `ControllerList` (Phase 4 right after `DashController`). Attaches two client-only `Attachment` emitters (`VanEngineAudioEmitter` at the hood, `VanTireAudioEmitter` at the lower chassis) to `DeliveryVan.Chassis.Chassis`  E**zero parts or welds added** (100% Moving Van Physics Rule safe) with `InverseTapered` 3D roll-off (`14..175` studs) so passengers and outside co-op teammates hear the van in 3D space:
      - **Ignition Startup / Shutdown & Stall Sputter:** `1987 Jeep Wrangler Engine Start` (`rbxassetid://9125345489`, smooth `1.65s` starter-catch envelope when entering `DriverSeat`) and `1988 Chevy Pickup Truck Rough Start Turn Off` (`rbxassetid://9125346576`, shutoff clunk on exit or metallic stall sputter on `VanStunned`).
      - **Layered 5-Gear Engine Idle & Driving Load:** `1934 Rolls-Royce 1 (SFX)` (`rbxassetid://9112919271`, `46.0s` vintage front-hood idle + rattle) + `1988 GMC Suburban 2 (SFX)` (`rbxassetid://9112736090`, `51.4s` heavy V8 driving hum) synced 1:1 to `DashController`'s 5-gear km/h RPM bands with brief mechanical gear-shift dips (`0.18s`) and extra low-end punch scaling with `UpgEngine` (`0..3`).
      - **Wet Asphalt vs. Off-Road Tire Roll & Drift/Brake Screech:** `Tires Constant On Bridge 1` (`rbxassetid://9112887000`, grounded speed-scaled tire hum shifting EQ warmer/crunchier off-road) + `Skids Tire Screeches On Dirt Pavement 4` (`rbxassetid://9119186275`, driven by lateral slip, `PoseDrift`, `PoseHandbrake`, and hard braking).
      - **Turbo `[Q]` Boost Roar & Blow-Off Release:** `Rumble Constant Roar Energy Building 1` (`rbxassetid://9118747824`) + `Whoosh Giant Swish By 5` (`rbxassetid://9120722836`) triggered locally (`VanController:GetBoostFovAdd()`) and remotely (`PoseBoost` drop) for co-op listeners.
      - **Dynamic Cabin Acoustic Muffler (`EqualizerSoundEffect`):** Muffles exterior highs inside the closed van (`HighGain = -10.5`, `MidGain = -2.2`, `LowGain = +2.4`) and smoothly opens up when rolling/breaking windows (`WindowRollL/R`, `WindowBrokenL/R`), leaning out, opening any van door, switching to `[V]` 3rd-person cam, or standing outside.
- **Studio Paths Modified/Created:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.AudioController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAudioController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified  Eregistered `VanAudioController`)
- **Repository Files Modified:** `GAME_DESIGN.md`, `LESSONS.md`, `DEVLOG.md`.
- **New Dependencies:**
  - Client audio containers: `SoundService.GameMusicAudio`; client-only `Attachment`s `VanEngineAudioEmitter` & `VanTireAudioEmitter` under `Workspace.DeliveryVan.Chassis.Chassis`.
  - 18 verified free official `APMOfficial` / `ProSoundEffects` Audio IDs (`9040209498`, `9044409538`, `9112775175`, `9114228774`, `1835248722`, `1835353529`, `9045758386`, `1837212740`, `1841714854`, `9120332419`, `9112919271`, `9112736090`, `9125345489`, `9125346576`, `9112887000`, `9119186275`, `9118747824`, `9120722836`).
- **Next Steps / Known Issues:**
  - Verified live in Play mode: `GameMusicAudio: 10/10 loaded | VanAudio: 8/8 loaded` (`18/18` sounds `IsLoaded == true` with valid `TimeLength > 0`, zero console errors from audio controllers); confirmed Prep vs. `ChaseActive = true` adaptive tension crossfade (`EerieTrackA 0.150 -> 0.022`, `TensionMusic 0.000 -> 0.340`, `PanicDrone 0.000 -> 0.210`), seated driving engine/tire scaling, and closed-cab vs. open-window EQ unmuffling (`HighGain -10.5 -> -4.6`). Studio returned cleanly to `Edit` mode.
  - Note for teammates: pre-existing `VanCamController` logged a `Script timeout: exhausted allowed execution time` in `populateViewportScene` (`line 189/190`) on Play boot (unrelated to audio; consider yielding periodically inside `populateViewportScene`).
  - Remember to **Commit Drafts** (`AudioController`, `VanAudioController`, `ControllerList`) in Roblox Studio Team Create!

---

## 2026-11-21  Ejusthyne1205 (via Antigravity)
- **Summary of Changes (Driver-Only In-Place Van Flip Button & Rollover Recovery):**
  - **Removed Legacy Top-Center `RIGHT VAN` Button (`ShiftController`):** Removed `RightVanBtn` from `ShiftHUD.ActionRow` to eliminate top-center clutter and prevent passengers from triggering road teleports.
  - **Driver-Only Bottom-Right `FLIP VAN` Button (`VanController`  Einside `VanSpeedometer`):**
    - Docked a slim, click-only (zero keybind) `198ÁE2px` retro-amber **`>> FLIP VAN <<`** button flush directly above the bottom-right `TELEMETRY` card (`UDim2.new(1, -20, 1, -166)`), created strictly inside `startDriveSession` (`DriverSeat` only) and destroyed cleanly on seat exit or seat switch (`ZIndexBehavior = Sibling`).
    - **Option A Adaptive Styling & 1st-Person Mouse Auto-Unlock:** Sits calmly in low-noise `"Outline"` style while upright (`Modal = false`, keeping 1st-person mouse-look completely untouched). After `0.35s` tilted/flipped (`UpVector.Y < 0.55`), displays a crisp crimson **`>> ROLLOVER // CLICK`** strip atop the button with a pulsing status pip, elevates `FlipVanBtn` to solid-amber `"Primary"` with animated flanking arrows, and sets `Modal = true` so 1st-person drivers immediately get a free cursor to click without pressing `V`  Eautomatically re-locking first-person (`Modal = false`) the instant the van is upright or clicked.
    - **Live Cooldown Bar & Co-op Pneumatic/Suspension FX:** Displays a synced countdown (`FLIP VAN (3.5S)`) + sweeping `2px` bottom recharge bar during cooldown (and `LOCKED (THREAT)` if grabbed by the Colossal Skinwalker). Listens to `DeliveryVan`'s `VanFlipSeq` attribute to immediately clear client-owned rollover spin, play a two-stage 3D co-op pneumatic air-jack puff (`rbxassetid://9120722836`) + bassy 4-tire suspension landing thud (`rbxasset://sounds/action_jump_land.mp3`), and trigger a subtle rider camera settle thump (`dmgShake`).
  - **Server-Validated Ground-Aware In-Place Flip (`ShiftService.flipVanInPlace`):**
    - Replaced `rightStuckVan` road teleport with strict `DriverSeat`-only in-place flip handling `"FlipVan"` (and `"ResetVan"`): enforces `3.5s` server cooldown (`FlipCooldownUntil` attribute), rejects during `ChaseState == "Ramming"`, preserves clean horizontal facing yaw even when completely upside down, raycasts center + 4 tire-footprint corners downward so slopes/curbs never bury wheels (`DeliveryVan` pivot sits `0.00` studs above tire bottoms ↁElifts cleanly to `bestY + 1.4` with a subtle `4.5` studs/s vertical settle hop), exempts all seated riders in `AntiExploitService`, and falls back to nearest road cell only if the van fell out of the world (`Y < -20`).
- **Studio Paths Modified:**
  - `ServerScriptService.Server.Services.ShiftService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` (modified)
- **New Dependencies:**
  - Replicated `DeliveryVan` attributes: `FlipCooldownUntil` (number), `VanFlipTargetCF` (CFrame), `VanFlipSeq` (number).
  - Reuses existing verified audio assets (`rbxassetid://9120722836`, `rbxasset://sounds/action_jump_land.mp3`)  Ezero new external dependencies.
- **Verification:** Live-verified in Play mode across all states with 3 screenshots (`flip_v2_upright`, `flip_v2_rollover`, `flip_v2_cooldown`): confirmed on-foot and `FrontPassengerSeat` show no button and server rejects spoofed passenger `FlipVan` calls (`VanFlipSeq = nil`); confirmed upright `DriverSeat` renders clean low-noise `>> FLIP VAN <<` flush above `TELEMETRY` (`Modal = false`); confirmed upside-down rollover (`UpY = -1.000`) activates crimson `>> ROLLOVER // CLICK` strip + solid-amber pulsing `>> FLIP VAN <<` + `Modal = true`; confirmed clicking flips cleanly **in place** (`UpY = 1.000`, `XZDrift = 0.23` studs, `Modal = false`, `Txt = FLIP VAN (2.9S)`, `CdVis = true`, spam click rejected during cooldown) with **zero console errors or warnings**. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`ShiftService`, `ShiftController`, `VanController`) in Team Create!

### Follow-up same date  EPrevent `ForestHunter` From Spawning/Attacking Inside Factories (`justhyne1205 (via Antigravity)`)
- **Root Cause Found:** `ForestHunter._getNearestSafety` looked for `Bay_Floor_Apron` inside `Workspace.StartArea` (which is a `Folder` without `GetPivot()`, while `Bay_Floor_Apron` actually lives inside `Workspace.Factory`), causing `startDist` to evaluate to `math.huge` 100% of the time  Eso players inside the back of the factory (or at a relocated Factory Depot when the van was away) satisfied `roadDist > 180 and vanDist > 180 and startDist > 180` and got jumped indoors.
- **Summary of Changes:**
  - **`ServerScriptService.Server.Services.MapService`:** Computed the exact rotated local-space bounding box (`depotLocalMin`, `depotLocalMax`) of `Factory` + `StartArea` + `SpawnLocation` during `captureDepotParts()` and exposed `MapService:GetCurrentDepotAnchorCF()`, `MapService:IsPositionInFactory(worldPos, margin?)`, and `MapService:GetFactorySafeCenter()`  Eautomatically tracking both the starting Factory and every relocated roadside Factory Depot down the highway at any rotation.
  - **`ServerStorage.Modules.Monsters.ForestHunter`:**
    - Added `ForestHunter:_isInsideFactory(pos, margin)` using `MapService:IsPositionInFactory` with a geometric `Factory`/`StartArea` vertical raycast fallback.
    - Blocked `ForestHunter` from spawning on any player inside a factory (`margin = 16`), fixed `_getNearestSafety` to use `MapService:GetFactorySafeCenter()` / `Workspace.Factory.Bay_Floor_Apron`, prevented `_findValidGroundPos` from picking spawn/creep positions inside factory walls, forced immediate `"Retreat"` if a chased player enters a factory (`margin = 10`), and added an attack-time guard in `_startAttack` so players can never take damage inside a factory.
- **Studio Paths Modified:**
  - `ServerScriptService.Server.Services.MapService` (modified)
  - `ServerStorage.Modules.Monsters.ForestHunter` (modified)
- **Verification:** Live-verified in Play mode with `DeliveryVan` parked `790+` studs away: standing deep in the back corner of the Factory `(83, 0, 440)` for `2.8s` (> 2 poll cycles) produced `ForestHunterActive = false` (`HP = 100`); stepping out into deep forest `(420, 6, 300)` spawned `ForestHunter` cleanly outdoors (`HunterPos = (335.8, 0, 369.1)`); returning inside the Factory immediately triggered `State = "Retreat"` and cleared cleanly (`Active = false`, `HP = 100`) with **zero console errors**. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`MapService`, `ForestHunter`) in Team Create!

### Follow-up same date  EAuthentic Auto-Shop Mechanic Audio for Van Upgrades & Repairs (`justhyne1205 (via Antigravity)`)
- **Root Cause Found:** Every van upgrade & repair played `Workspace.StartArea.VanUpgradeStation.DockingPad.GarageAudio.GarageChimeSFX` (`rbxassetid://9069609200`  Ea loud meme rejoin audio blasting at `RollOffMaxDistance = 10000`) layered over `WeldClankSFX` (`rbxasset://sounds/action_jump_land.mp3` at `Volume = 0.80`, `RollOffMaxDistance = 10000`).
- **Summary of Changes:**
  - Replaced all harsh van-garage sounds in both the place (`Workspace.DeliveryVan.Chassis.Chassis.WeldingFXMount` and `Workspace.StartArea.VanUpgradeStation.DockingPad.GarageAudio`) and **`ServerScriptService.Server.Services.UpgradeService`** with verified free official **`ProSoundEffects`** auto-shop tool audio at balanced volumes (`0.24 E.42`) and realistic 3D spatial `InverseTapered` roll-off (`10..80` studs):
    - **Pneumatic Impact Wrench (`WeldClankSFX` `rbxassetid://9117703983` & `ImpactWrenchAltSFX` `rbxassetid://9117704306`):** Alternates crisp air-gun bolt-tightening bursts with subtle organic pitch variation on upgrades and repairs.
    - **Warm Welding Arc Sparks (`WeldArcSFX` `rbxassetid://9119992532` with warm `EqualizerSoundEffect`):** Layered smoothly on repairs alongside `WeldingSparks:Emit(50)`.
    - **Socket Ratchet Wrench (`RatchetWrenchSFX` `rbxassetid://9118046636`):** Follows at `+0.50 E.55s` with clean metallic bolt-locking clicks; previous tool sounds stop cleanly before retriggering so rapid clicks never stack loud noise.
    - **Station Audio Cleanup:** Replaced `GarageChimeSFX` (`9069609200` completely removed from place and `UpgradeService`) and upgraded `PneumaticHissSFX` (`action_falling.mp3` ↁE`rbxassetid://9125788628`, pneumatic mechanical clunk + air burst at `Volume = 0.36`, `RollOffMaxDistance = 75`).
- **Studio Paths Modified:**
  - `ServerScriptService.Server.Services.UpgradeService` (modified)
  - `Workspace.DeliveryVan.Chassis.Chassis.WeldingFXMount` (updated/added `Sound` children  Ezero parts or welds added)
  - `Workspace.StartArea.VanUpgradeStation.DockingPad.GarageAudio` (updated `GarageChimeSFX` & `PneumaticHissSFX`)
- **Verification:** Live-verified in Play mode: `6/6` official `ProSoundEffects` audio assets reported `IsLoaded = true` with valid durations (`0.63s..1.44s`), `Legacy9069609200Found = false`; tested live docked `UpgradeAction("Buy", "Engine")` (`ImpactB -> Ratchet`, `Chime = false`) and `UpgradeAction("RepairZone", "Front")` (`ImpactB + Arc -> Ratchet`, `Chime = false`) with **zero console errors**. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`UpgradeService`) in Team Create!

---

## 2026-11-21  ERiplatki (via Antigravity)  EFirst-Person Camera/FOV Fix & 7 New Monsters
- **Focus:** Fixed first-person van driving camera shake / FOV oscillation bug and implemented all 7 remaining monsters with new procedural 3D rigs based on the reference artwork.
- **Summary of Changes:**
  - **First-Person Camera Shake & FOV Fix (`VanController`, `AtmosphereCameraController`):** Removed competing `cam.FieldOfView` writes from `VanController`'s `PreSimulation` loop (replaced with `VanBoostFov` attribute + `VanController:GetBoostFovAdd()`), zeroed first-person cab translational jitter (`posX = 0, posY = 0`), slowed suspension sway to gentle low-frequency breathing (`<= 0.08°`), raised crash `deltaV` jolt threshold from `18` to `42` studs/s, and unified Boost + Speed FOV inside `AtmosphereCameraController`'s `RenderStepped` (`Camera - 8` strip / `Camera + 8` apply).
  - **ShiftService Extensions (`ShiftService`):** Added `ShiftService:AddCash(delta)` and `ShiftService:SkipActiveStop(reason)` for cargo theft penalties and Hitchhiker cash tips.
  - **7 New Monsters (`ServerStorage.Modules.Monsters.*`, `MonsterService`, Client Controllers, `ControllerList`, `ShiftController`, `FlashlightController`):**
    1. **Dashboard Gremlin (`GremlinMonster` / `GremlinMonsterController`):** Bat-eared scaly green gremlin on `Cab.Hood` (`GremlinMonster3D`, 30 parts) that cuts headlights and scrambles `TrackerScreen` radar into green static until flung off by hard braking or rapid swerving.
    2. **Stare Monster / Rearview Phantom (`StareMonster` / `StareMonsterController`):** Pitch-black dripping toothy shadow figure (`StareMonster3D`, 19 parts) creeping down the cargo aisle toward the driver when unobserved; freezes and dissolves over `4.0s` when observed via `RearviewMirror` / cab look (`StareGaze`).
    3. **Backdoor / Cargo Monster (`CargoMonster` / `CargoMonsterController`):** Bat-winged wrench-wielding gargoyle imp (`CargoMonster3D`, 18 parts) rattling `RearDoors` (`[E]` `CargoDefend` / Horn / Boost counterplay; steals 1 E boxes, skips active stop, and deducts `$75` on breach).
    4. **Porch Lurker (`PorchMonster` / `PorchMonsterController`):** Tall gaunt grinning pale doorway lurker (`PorchMonster3D`, 23 parts) arming at delivery `DropoffPad`s; lunge deals `-35` HP + knockback unless driven inside by shining tactical Flashlight (`PorchFlash`).
    5. **Phantom Semi (`PhantomSemiMonster` / `PhantomSemiController`):** Colossal `Bus` / `Semi` / `Van` shell with crimson windshield and blazing photophores carried on 6 massive pale spider limbs (`PhantomSemi3D`, 24 parts); holding lane + Horn `[H]` / flashing `[L]` vaults it over the van, whereas swerving or colliding stalls the van.
    6. **The Fogwardens (`FogMonster` / `FogMonsterController`):** Pack of 3 dark/pale Fogwardens + 6 rising grasping hands (`FogMonster3D`, 34 parts) at `BackFogBarrier` with 3 proximity layers pushing on-foot players north (`FogWardenKnockback`) until scattered by Flashlight (`FogFlash`) or Horn `[H]`.
    7. **The Hitchhiker (`HitchhikerMonster` / `HitchhikerController`):** Rare high-speed road encounter (`Hitchhiker3D`, 6 parts): `"Middle"` mannequin (hitting triggers `ChaseMonster(75)`) or `"Shoulder"` umbrella figure (slowing down boards them for a `+$150` tip at the next completed delivery).
  - **Cmdr Commands:** Added `gremlinmonster`, `staremonster`, `cargomonster`, `porchmonster`, `phantomsemi`, `fogmonster`, and `hitchhiker` (`spawn | trigger | clear`) under `ServerScriptService.Cmdr.Commands`.
- **Studio Paths Modified/Created:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController` & `AtmosphereCameraController` (modified: camera shake/FOV fix)
  - `ReplicatedStorage.Shared.NetDefs` (modified: added `StareGaze`, `CargoDefend`, `PorchFlash`, `HitchhikerInteract`, `FogFlash`)
  - `ServerScriptService.Server.Services.ShiftService` & `MonsterService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`, `ShiftController`, `FlashlightController` (modified)
  - `ServerStorage.Modules.Monsters.{GremlinMonster,StareMonster,CargoMonster,PorchMonster,PhantomSemiMonster,FogMonster,HitchhikerMonster}` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{GremlinMonsterController,StareMonsterController,CargoMonsterController,PorchMonsterController,PhantomSemiController,FogMonsterController,HitchhikerController}` (created)
  - `ServerScriptService.Cmdr.Commands.{gremlinmonster,staremonster,cargomonster,porchmonster,phantomsemi,fogmonster,hitchhiker}` + `*Server` (created)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **New Dependencies:** C2S remotes `StareGaze`, `CargoDefend`, `PorchFlash`, `HitchhikerInteract`, `FogFlash`; attributes on `DeliveryVan` (`VanBoostFov`, `Gremlin*`, `Stare*`, `CargoThreat*`, `PhantomSemi*`, `Hitchhiker*`), `Workspace` (`PorchThreat*`), and `Player` (`PorchKnockback`, `FogWarden*`).
- **Verification:** Verified in Studio Play mode: standing FOV steady (`70.000..70.000 spread=0.000`), seated `DriverSeat` `LockFirstPerson` (`FOV=71.343..71.492 spread=0.1490`, `CamPosY spread=0.0244`, `VanBoostFov=0`); all 7 Cmdr commands verified (`GremlinMonster3D=30`, `StareMonster3D=19`, `CargoMonster3D=18`, `PorchMonster3D=23`, `PhantomSemi3D=24`, `FogMonster3D=34`, `Hitchhiker3D=6`, all `gone=true` on clear), with zero game-script errors in `get_console_output`. Studio returned cleanly to `Edit` mode.

---

## 2026-11-21  ERiplatki (via Antigravity)  ESculpted Saved Monster Assets & Controller Cloning Refactor
- **Focus:** Replaced runtime procedural part builders across all 8 newly added monsters with high-detail sculpted `Model` assets saved in `ReplicatedStorage.Assets.Monsters` (matching the bone-`Model` + `<BoneName>Pivot` pattern of `Monster2_Window`, `Monster3_DoorRipper`, and `Monster6_Skinwalker` and styled closely after the 9 reference images) and updated all 8 client controllers to clone and animate them.
- **Summary of Changes:**
  - **11 Saved Sculpted Monster Models (`ReplicatedStorage.Assets.Monsters`):**
    - `Monster7_ForestHunter` (8 bones, 108 parts), `Monster4_Gremlin` (7 bones, 81 parts), `Monster3_Stare` (6 bones, 77 parts), `Monster5_Cargo` (6 bones, 68 parts), `Monster9_PorchLurker` (6 bones, 88 parts), `Monster1_FogWardens` (9 bones, 109 parts), `Monster10_PhantomBus` (13 bones, 122 parts), `Monster10_PhantomSemi` (13 bones, 115 parts), `Monster10_PhantomVan` (13 bones, 114 parts), `Monster11_Hitchhiker_Middle` (1 bone, 27 parts), and `Monster11_Hitchhiker_Shoulder` (1 bone, 28 parts).
  - **Client Controller Cloning Refactor (`StarterPlayer.StarterPlayerScripts.Client.Controllers.*`):**
    - Refactored `ForestHunterController` (`ForestHunter3D`, `audioAnchor = ChestCore`), `GremlinMonsterController` (`GremlinMonster3D`, `audioAnchor = Ribcage`, animates `Jaw`), `StareMonsterController` (`StareMonster3D`, `audioAnchor = RibCageCore`, `baseTrans` fade preservation), `CargoMonsterController` (`CargoMonster3D`, `audioAnchor = Chest`), `PorchMonsterController` (`PorchMonster3D`, `audioAnchor = RibCage`, `baseTrans` fade preservation on `Retreating`), `PhantomSemiController` (`PhantomSemi3D`, `audioAnchor = HullCore`, variants `Bus`/`Semi`/`Van`), `FogMonsterController` (`FogMonster3D`, `audioAnchor = W2_Core`), and `HitchhikerController` (`Hitchhiker3D`, `audioAnchor = Chest` / `CoatTorso`, reads `RootBone` pivot) to clone from `ReplicatedStorage.Assets.Monsters`.
  - **Verification:** Play-mode Cmdr sweep across all 8 commands (`forestmonster`, `gremlinmonster`, `staremonster`, `cargomonster`, `porchmonster`, `phantomsemi`, `fogmonster`, `hitchhiker`) via `CmdrFunction:InvokeServer` confirmed every cloned `Workspace.*3D` model spawns with its full saved `BasePart` count (`ForestHunter3D=108`, `GremlinMonster3D=81`, `StareMonster3D=77`, `CargoMonster3D=68`, `PorchMonster3D=88`, `PhantomSemi3D[Van]=114`, `FogMonster3D=109`, `Hitchhiker3D[Shoulder]=28`, `Hitchhiker3D[Middle]=27`), triggers cleanly, and cleans up (`cleared=true`) with zero game-script runtime errors in `get_console_output`. Studio stopped back to `Edit` mode.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Assets.Monsters.{Monster7_ForestHunter,Monster4_Gremlin,Monster3_Stare,Monster5_Cargo,Monster9_PorchLurker,Monster1_FogWardens,Monster10_PhantomBus,Monster10_PhantomSemi,Monster10_PhantomVan,Monster11_Hitchhiker_Middle,Monster11_Hitchhiker_Shoulder}` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{ForestHunterController,GremlinMonsterController,StareMonsterController,CargoMonsterController,PorchMonsterController,PhantomSemiController,FogMonsterController,HitchhikerController}` (modified)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.

---

## 2026-11-21  ERiplatki (via Antigravity)  EDetail & Remodel Pass: FogWardens, Phantoms, Cargo, Porch Lurker
- **Focus:** Upgraded sculpted detail on `Monster1_FogWardens`, fully remodeled all 3 phantom variants (`Monster10_PhantomBus`, `Monster10_PhantomSemi`, `Monster10_PhantomVan`), slightly remodeled/detailed `Monster5_Cargo` and `Monster9_PorchLurker`, and aligned `PhantomSemiController`'s spider-limb kinematics.
- **Summary of Changes:**
  - **`Monster1_FogWardens` (`9` bones, `290` parts):** Added 14-lock billowing black hair crown, hollow skull face & jagged mouth slits, striated pectorals/ribs/tar drips, barbed-wire sash with protruding barbs on Warden 1; smoky crown, etched ribs, dual-layered tattered shroud & floating grinning shadow-maw shard on Warden 2; bulbous pale-ivory faceless cranium tapering to a sharp point with skull root veins, exposed spine vertebrae/10 ribs, dense gnarled twigs, and double-jointed clawed arms on Warden 3; plus articulated 5-fingered pale hands (`Hand1`..`Hand6`).
  - **All 3 Phantoms (`13` bones each: `Bus` `252` parts, `Semi` `232` parts, `Van` `220` parts):** Rebuilt all 6 spider-humanoid limbs (`Leg_L1..3_U/L`, `Leg_R1..3_U/L`) in arched road stance with muscle ridges, rot veins, knobby elbows/wrists, palms, and 5 segmented crooked fingers; added torn underbelly chassis frames with 24+ hanging roots/cables/tendrils; and sculpted unique high-detail exteriors (Bus: `ROUTE` header, roof AC + hatches, 5 amber markers, split crimson windshield + wipers, wing mirrors, corrugated grill, tow shackles, 5 side windows per side; Semi: slatted vertical radiator, bull-bar bumper, dual chrome/rusted smokestacks, sleeper portholes, fuel tanks, air horns, visor + big-rig mirrors; Van: sloped hood, roof rack + strobe bar, body ribs, ajar double rear doors). Updated `PhantomSemiController:stepSemi` (`liftY = 11.5`, `splay = 48°`, `lowerAngle = splay * 1.32`, radial `yawSpread`, per-variant `shoulderX` & `legZOffsets`).
  - **`Monster5_Cargo` (`6` bones, `113` parts):** Slight remodel with bat-eared gargoyle snout & fangs, dorsal spikes, folded swept-back leathery bat wings with apex claw & finger struts, S-curved barbed imp tail, detailed rusted open-end/box-end mechanic's wrench in `ArmR`, and true digitigrade hock legs with 3 clawed toes.
  - **`Monster9_PorchLurker` (`6` bones, `107` parts):** Refined doorway horror anatomy with elongated cranium, bruised orbital rings around dark eyes + glints, narrow nose, upturned crescent grin with gums + 16 individual upper/lower teeth, draped parted jet-black hair locks, clavicles/neck tendons/ribs, forearm tendons, and 5-fingered hands.
  - **Verification:** Play-mode Cmdr sweep (`fogmonster`, `phantomsemi`, `cargomonster`, `porchmonster`) confirmed `FogMonster3D` (`290`), `PhantomSemi3D[Semi]` (`232`), `CargoMonster3D` (`113`), and `PorchMonster3D` (`107`) all spawned with exact part counts, triggered, and cleaned up (`cleared=true`), with zero game-script errors in `get_console_output`. Studio stopped cleanly to `Edit` mode.
- **Studio Paths Modified:**
  - `ReplicatedStorage.Assets.Monsters.{Monster1_FogWardens,Monster10_PhantomBus,Monster10_PhantomSemi,Monster10_PhantomVan,Monster5_Cargo,Monster9_PorchLurker}`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.PhantomSemiController`
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.

---

## 2026-11-21  ERiplatki (via Antigravity)  EDetail Pass: Stare Monster & Hitchhiker Shoulder
- **Focus:** Upgraded sculpted detail on `Monster3_Stare` and `Monster11_Hitchhiker_Shoulder` in `ReplicatedStorage.Assets.Monsters`.
- **Summary of Changes:**
  - **`Monster3_Stare` (`6` bones, `122` parts):** Upgraded with wispy rising ink crown spikes & floating ink splatter droplets, hollow glowing-white oval eyes with pitch-black pinpoint pupils, streaking pale tear tracks (`TearMain` / `TearDrop`) down both cheeks, 16 uneven teeth forming an upturned crescent grin with chin drips, 10 protruding rib contours + sternum + vertebrae + `StareShadowMist` `ParticleEmitter` on `RibCageCore`, shoulder shadow wisps, dripping tar tendrils down the arms/torso, 5-fingered shadow claws, and melting ink-puddle feet with ankle wisps.
  - **`Monster11_Hitchhiker_Shoulder` (`1` bone `RootBone`, `101` parts):** Upgraded with layered trench coat (`CoatTorso`, storm cape, wide collar, lapels, epaulets, 6 tarnished brass buttons, cinched waist belt + buckle, lower skirt panels), deep overshadowed multi-panel hood concealing a dark face void with faint pale chin & damp hair wisps, detailed weathered leather suitcase with brass clasps & reinforced corners in the left hand, classic 8-ribbed domed octagonal black umbrella with J-hook wooden handle, steel ribs, brass tips & ferrule tip in the right hand, plus muddy rubber rain boots.
  - **Verification:** Play-mode Cmdr sweep (`staremonster` and `hitchhiker spawn shoulder`) confirmed `StareMonster3D` (`122` parts) and `Hitchhiker3D` (`Shoulder`, `101` parts) spawned accurately, triggered/cleared cleanly (`cleared=true`), and produced zero game-script errors in `get_console_output`. Studio returned to `Edit` mode.
- **Studio Paths Modified:**
  - `ReplicatedStorage.Assets.Monsters.{Monster3_Stare,Monster11_Hitchhiker_Shoulder}`
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.

---

## 2026-11-21  ERiplatki (via Antigravity)  EPhantom Procedural Spider-IK & Tripod Gait Animation
- **Focus:** Upgraded `PhantomSemiController` (`Monster10_PhantomBus`, `Monster10_PhantomSemi`, `Monster10_PhantomVan`) to a Chaser-style procedural animation system with analytical 2-bone spider IK, world-space alternating tripod gait, hull suspension springs, and pooled debris bursts.
- **Summary of Changes:**
  - **2-Bone Analytical Spider IK (`PhantomSemiController:solvePhantomLegIK`):** Replaced fixed sinusoidal angles with world-space 2-bone law-of-cosines IK (`LEG_L1 = 9.2`, `LEG_L2 = 15.6`) aligned to the saved `Leg_*_U` (`+Y`) and `Leg_*_L` (`-Y`) bone pivots with upward/outward elbow splay and forward-fanned hand frames.
  - **World-Space Alternating Tripod Gait & Ground Raycasting (`sampleGroundY`):** Plants all 6 hands onto raycasted asphalt/terrain (`{L1,R2,L3}` vs `{R1,L2,R3}` alternating tripod groups), computing real-time velocity lead, triggering parabolic step arcs when planted feet lag `> 7.5` studs (with `> 15.0` emergency catch-up), playing throttled spatial footstep thuds (`action_jump_land.mp3`), and spawning `BulkMoveTo` asphalt/dirt debris (`MAX_DEBRIS = 36`, cleaned in `destroyRig()`).
  - **Hull Suspension Springs & State Choreography:** Added damped spring physics (`hullBob`, `hullPitch`, `hullRoll`), a distance-based crouch-to-gallop reveal (`liftY = 8.4 -> 11.8`, `splayX = 11.4 -> 15.2`), multi-phase `Leaping` choreography (crouch coiling `u < 0.18` -> aerial vault `+28` studs with splayed reaching limbs `0.18..0.86` -> landing brace + debris blast `>= 0.86`), and crash pitch recoil on `Impact`.
  - **Verification:** Play-mode `CmdrFunction:InvokeServer` test (`phantomsemi spawn` -> `0.85s` gait check -> `trigger` -> `clear`) rolled `Bus` (`252` parts, exact match), recorded `ProceduralStepCount = 30` with `99.82` studs of smooth world foot travel, `hullStartY = 8.01 -> leapY = 25.79`, all `252` parts finite (`finite = true`), zero leftover debris/models after `clear`, and zero game-script errors in `get_console_output`. Studio returned to `Edit` mode.
- **Studio Paths Modified:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.PhantomSemiController`
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.

---

## 2026-11-21  ERiplatki (via Antigravity)  EArachnid Gait & IK Refinement on Phantoms
- **Focus:** Fixed mechanical/bouncy visual artifacts in `PhantomSemiController` so all 3 Phantoms move with lifelike arachnid/insectoid locomotion.
- **Summary of Changes:**
  - **Smooth Dead-Reckoning & Ground Filtering (`PhantomSemiController`):** Sampled velocity only on replicated `PhantomSemiPos` changes and dead-reckoned `renderPos` per frame (`Lerp` gain `10`) with a downward ground raycast (`refY + 5.5` down `18` studs) + smoothed `smoothGroundY`, eliminating 20 Hz jitter and overhead prop raycast spikes.
  - **Synchronized Metachronal Tripod Gait & Clamped Reach:** Separated neutral stance (`getNeutralFootPos`, `splayX = 10.6..12.0`, `zFlares = ±2.2`) from clamped landing lead (`leadDist <= 7.6`, max shoulder reach `<= 16.5` studs) with synchronized 3+3 tripod triggers (`stepThresh = 7.2`, emergency `11.5`), `(legIdx - 1) * 0.015s` front-to-back wave delay, `smoothstep` horizontal sweep, and steep `sin^0.72` liftoff/stab arcs  Eeliminating `maxDist` bone over-extension.
  - **Coplanar Upper Knee + Yaw-Locked Lower Hand (`solvePhantomLegIK`):** Aligned `upperCF` to each leg's radial plane so elbows stay arched high above `HullCore`, while locking `lowerCF` to steady `handFwd` so planted fingers never spin sideways on the asphalt as the body passes overhead. Switched chassis springs to critically damped heavy suspension (`stiffness = 140, damping = 24`, clamped `±0.9` studs).
  - **Verification:** Play-mode instrumentation (`phantomsemi spawn` -> `0.85s` gait check -> `trigger` -> `clear` via `CmdrFunction:InvokeServer`) rolled `Van` (`220` parts, exact match), recording `steps = 30`, `finite = true`, `maxHullSpeed = 105.57` studs/s, `elbowDeltaY = +6.20..+7.54` studs above `HullCore`, `wristStuck = 5` / `wristSwing = 9` confirming immobile road stance holds, `hullY = 11.41 -> 15.23` on leap, `cleared = true`, `debris = 0`, and zero game-script errors in `get_console_output`. Studio returned to `Edit` mode.
- **Studio Paths Modified:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.PhantomSemiController`
- **Repository Files Modified:** `DEVLOG.md`.

---

## 2026-11-21  ERiplatki (via Antigravity)  EPhantom Spawn Buff & Smart Ambient AI Traffic
- **Focus:** Increased Phantom Semi spawn rate and added realistic ambient AI road cars (`TrafficSedan` + `TrafficService`) so oncoming headlights in the fog create genuine uncertainty alongside Phantoms.
- **Summary of Changes:**
  - **Phantom Spawn Frequency (`ServerStorage.Modules.Monsters.PhantomSemiMonster`):** Lowered `FirstDelayMin`/`Extra` from `62`/`35` to `24`/`16` (`24 E0s`), `CooldownMin`/`Extra` from `65`/`35` to `36`/`22` (`36 E8s`), and `MinDriveSpeed` from `32` to `24` studs/s.
  - **`ReplicatedStorage.Assets.Vehicles.TrafficSedan` (`115` parts, `8.08 ÁE5.41 ÁE17.51` studs):** Modeled working retro boxy sedan after `Prop_CarWreck_Rusted` proportions with closed hood, 6-slat recessed grille, quad round headlights + twin long-throw `SpotLight`s (`Brightness = 7.5`, `Range = 135`, `Angle = 44`), intact dark glass, driver silhouette, red `BrakeLight`s, white `ReverseLight`s, tintable `PaintPart`s (5 muted colors), and 4 rolling/steering wheel sub-models (`WheelFL`/`FR`/`RL`/`RR`).
  - **`TrafficService` + `ServiceList` + Cmdr `traffic` (`spawn | status | clear`):** Streams max `2` ambient sedans (`Workspace.AmbientTraffic`, `Persistent` streaming, `DESPAWN_DIST = 720`) every `18 E2s` while driving (paused when `PhantomSemiActive == true`). Follows `ProceduralRoadGraph` curves via Bezier splines in the right lane (`+11.5` studs), smoothly passes around partial obstructions (`Passing`), brakes/stops and honks if `DeliveryVan` blocks the entire road (`Waiting`), and shifts into `Reversing` (`-20` studs/s, `ReverseLight`s ON) after `3.4s` to take alternate intersection exits or perform a `1.15s` turnaround (`UTurn`). Fixed an initial Play-test issue where `DESPAWN_DIST = 540` was shorter than warehouse distance to `cell 0,3` (`~550` studs).
  - **Verification:** Play-mode Cmdr test (`traffic spawn` -> `traffic status` -> `traffic clear`) spawned `TrafficSedan_2` on `cell 0,2 (oncoming)` with `115` parts and `2` enabled `SpotLight` beams (`state=Driving, spd=50`), drove `24.18` studs in `0.45s`, cleaned up (`remaining=0`), verified `PhantomSemiMonster.Config` (`FirstDelay=24..40, Cooldown=36..58, MinDriveSpeed=24`), and logged zero game-script errors in `get_console_output`. Studio returned to `Edit` mode.
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.Monsters.PhantomSemiMonster` (modified)
  - `ReplicatedStorage.Assets.Vehicles.TrafficSedan` (created)
  - `ServerScriptService.Server.Services.TrafficService` (created) & `ServerScriptService.Server.Core.ServiceList` (modified)
  - `ServerScriptService.Cmdr.Commands.traffic` & `trafficServer` (created)
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.

---

## 2026-11-21  ERiplatki (via Antigravity)  ECustom R6 Walk/Run Animations & 0.1s Sprint Loop Fix (`The game part` v201, v203)
- **Summary of Changes:**
  - Replaced R6 locomotion animations across `StarterPlayer.StarterCharacterScripts.Animate`, `Workspace.Rig.Animate`, `Workspace.MonsterModels.Rig.Animate`, and `ReplicatedStorage.Assets.Animations.Animations`: set Run (`RunAnim`) to `rbxassetid://114255023516337` and Walk (`WalkAnim`) to `rbxassetid://108167055712897`.
  - Updated `onRunning(speed)` to transition smoothly between `run` (sprinting / `> 18.5` studs/s) and `walk` with velocity-scaled playback speed, bypassed `SprintController` `stepR6Locomotion` so native `Animator:LoadAnimation` drives replication directly, and archived the old procedural keyframe sequences to `ServerStorage.R6_AnimationRig.AnimSaves`.
  - **Fixed `0.1s` Sprint Snap-Back Bug (v203):** Replaced the hardcoded `playAnimation("walk", ...)` inside legacy `Animate`'s `0.1s` `move(time)` loop (`pose == "Running"`) so it continuously checks `player:GetAttribute("IsSprinting") == true` or `currentSpeed > 18.5` (scaling `run` by `currentSpeed / 24.8` and `walk` by `currentSpeed / 16.0`), connected a real-time `player:GetAttributeChangedSignal("IsSprinting")` listener, and wrapped `currentAnimTrack:AdjustSpeed` with nil checks.
- **Studio Paths Modified:**
  - `StarterPlayer.StarterCharacterScripts.Animate` (modified)
  - `Workspace.Rig.Animate`, `Workspace.MonsterModels.Rig.Animate` (modified)
  - `ReplicatedStorage.Assets.Animations.Animations` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.SprintController` (modified)
  - `ServerStorage.R6_AnimationRig.AnimSaves` (archived old sequences)
- **Verification:** Playtest confirmed `char.Animate.walk.WalkAnim` = `rbxassetid://108167055712897` and `char.Animate.run.RunAnim` = `rbxassetid://114255023516337` load and transition cleanly on sprint with zero console errors; saved **`The game part`** versions **201** and **203**.

---

## 2026-11-21  ERiplatki (via Antigravity)  EVan Upgrade Station 2D Terminal-Green CRT Overhaul (`The game part` v211)
- **Summary of Changes:**
  - **Fixed Blank 3D CRT Monitor (`Workspace.StartArea.VanUpgradeStation.TerminalConsole`):** Diagnosed `ScreenPart.LookVector` pointing back into the CRT housing (`+X`); replaced `GarageScreenGui` with decorative `StandbyScreenGui` (`Face = Enum.NormalId.Back`, `// GARAGE DIAGNOSTICS READY  EPRESS [E]`), removed `ClickDetector`/`ProximityPrompt` children from static prop buttons (`ButtonPrev`, `ButtonBuy`, `ButtonNext`), and added a single `ShopPrompt` (`ActionText = "Open Garage Terminal"`, `ObjectText = "Van Upgrade Station"`, `ShopId = "VanUpgrades"`, tag `"ShopPrompt"`).
  - **2D Phosphor Terminal-Green CRT UI (`StarterPlayer.StarterPlayerScripts.Client.Controllers.UpgradeShopController`):** Rebuilt `VanUpgradesGui` matching `UITheme` and `PersonalUpgradeController` (`0px` sharp corners, mitered stroke, `RobotoMono`, `BgDeep`, `BgRow`, `BgTrack`, non-interactive `ScanlineOverlay` with looping `SweepBar` phosphor sweep gradient, live `>> TEAM CASH`, docking/phase banners, all 4 rows `Engine`/`Lights`/`Armor`/`Cargo` with stat preview deltas & `LV. X/3` pips, `BUY`/`LOCKED`/`MAXED`, `DONE`, `Escape` close) while preserving real-time `DeliveryVan.UpgradeAttachments` updates and attribute syncing (`VanDocked`, `UpgEngine`, `UpgLights`, `UpgArmor`, `UpgCargo`).
  - **Server Docking & Feedback (`ServerScriptService.Server.Services.UpgradeService`):** Removed `hookPhysicalButtons()` while preserving server-authoritative `DockingZone` checks, runway LEDs, welding/pneumatic SFX, team notifications, and `UpgradeAction` remote (`InPrep` and `Success` fields in `UpgradeState`). *(Note: garage audio assets in `UpgradeService` were later upgraded to official `ProSoundEffects` clips in a follow-up teammate pass.)*
- **Studio Paths Modified:**
  - `Workspace.StartArea.VanUpgradeStation.TerminalConsole` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.UpgradeShopController` (modified)
  - `ServerScriptService.Server.Services.UpgradeService` (modified)
- **Verification:** Verified `StandbyScreenGui` orientation in Edit mode; in Playtest verified `ShopPrompt` (`ShopId = "VanUpgrades"`), `ShopService:OpenShop(player, "VanUpgrades")` opening `VanUpgradesGui`, visual screenshot layout, and zero errors in `UpgradeShopController`/`UpgradeService`; saved **`The game part`** **Version 211**.

---

## 2026-11-21  ERiplatki (via Antigravity)  EDelivery Van Damage, Ramming Destruction, Tiered Repair Bay & 6-Ch CCTV (`The game part` v224)
- **Summary of Changes:**
  - **Persistent 6-Zone Van Damage & Visuals (`ReplicatedStorage.Shared.VanDamage`, `VanDamageService`, `VanController`, `VanDrive`):**
    - Tracks 6 persistent zones (`Front`, `Body`, `Headlights`, `Windshield`, `WindowL`, `WindowR`) + `VanHealth` (`StageCosts` for `LV.1` Minor / `LV.2` Moderate / `LV.3` Severe/Shattered).
    - Drives deformable `FrontBumperJoint`/`HoodJoint` welds, `Cab.Hood.RadiatorSmokeMount.RadiatorSmoke`, `DamageVisuals` dent plates, 3-stage `WindshieldCrackGui` (`12` spiderweb lines), `HeadlightR` blowout & `DmgHeadlights` (`35 E4`) flicker when `HeadlightsOn == true`, and persistent shattered cab windows (removed 6s auto-heal and shift-reset glass healing; `WindowMonsterController` adds jagged shards, fog wisps, speed-scaled wind SFX, and `4.2s` broken-window breach).
    - Client collision detection splits bumper `"Ram"` (`flatSpeed >= 22`, `0.75s` per-part cooldown) from solid `"Crash"` (`deltaVel >= 20`, `prevFlatSpeed >= 24`, `0.45s` cooldown); server `VanDamageService` ignores `< 20` studs/s, enforces `0.95s` damage tick cooldown, deals `0` van self-damage on light props `< 34` studs/s, reduces heavier damage via Armor level, launches props on `"RammedDebris"`, shoves `CarWreck`, and calls `TrafficService:WreckCar`.
  - **Collidable Breakables + Speed-Based Bending Lamps & Trees (`ChunkBuilder`, `MapService`, `VanDamageService`):**
    - Cleared `NON_COLLIDING_KITS` (only `Infra_PowerWire_20m`, `Prop_DeadGrass_Cluster`, `Prop_BrambleBush_Dead` remain non-colliding), set `StartAreaForest` `CanQuery = true`, and updated `ChunkBuilder.ReleaseChunk`/`acquireAsset` to discard destroyed parts and reset pooled/bent props.
    - Streetlamps & utility poles bend away from impact (`10° E2°`, cap `48°`) and snap off (`RammedDestroyed`, unanchored, lights off) at `>= 52 - armorLv * 5` studs/s or `>= 44°` cumulative bend; trees (excluding stumps) bend slightly (`2.5° E.5°`, max `12°`) while remaining anchored.
  - **Tiered 3-Stage Repair Bay (`VanUpgradesGui`  E`UpgradeShopController`, `UpgradeService`):**
    - Added **`UPGRADES`** and **`REPAIR BAY`** tabs with damaged count badge, live `HULL INTEGRITY` bar, 3 status pips per component, step repair (`FIX -1` via `RepairZoneStep`, restoring `LV.3` shattered glass down to `LV.2` cracked `WindowCrackR/L = 2`), per-section `ALL`/`REPAIR` (`RepairZone`), and `REPAIR ALL (-10%)`.
  - **In-Cab 6-Channel CCTV (`VanCamController`, `StareMonsterController`, `StareMonster`):**
    - Mounted `Cam1_Rear`, `Cam2_Cargo`, and `Cam4_Side` props; wired clickable `CamMonitor` + `CamBtn1`–`CamBtn5` + `[G]` across `CH1`–`CH5` and `CH0` 5-tile grid; looking at `CamMonitor` on Stare-visible channels (`CH1`, `CH3`, `CH0`) counts as Stare gaze lock. Fixed `hookedVan` replication race on `CamMonitor.SurfaceGui.Screen.LiveFeedContainer.LiveViewport`, shifted `CAM 01` forward (`0, 6.1, -2.5`), filtered per-frame cloning sync to dynamic/damageable parts, and enforced `>= 0.10s` spacing on `StareGaze` flips.
  - **Removed Security Shutters & Fixed DriverSeat / Window Cover Playtest Bugs (`VanDrive`, `VanController`, `NetDefs`, `WindowMonster`, `WindowMonsterController`):**
    - Removed `Cab.SecurityShutterL/R`, `VanShutterToggle`, and all shutter joints/attributes/prompts.
    - Fixed `DriverSeat` "can't drive" glitch (`chassis:SetNetworkOwner(driverPlayer)` + `0.12s`/`0.35s` re-asserts, zero server wheel brake `MotorMaxTorque`, destroy slide welds + clear `PlatformStand` + 1 `Heartbeat` before `seat:Sit(hum)` with `0.30s` retry loop; client `WASD`/Arrow blend & `VanSwitchActive` re-check).
    - Restricted `[Z]`/`[X]` covers & threat-only banner strictly to `FrontPassengerSeat`.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.VanDamage` (created), `ReplicatedStorage.Shared.NetDefs` (modified)
  - `ServerScriptService.Server.Services.{VanDamageService,TrafficService,UpgradeService,MapService}` (modified/created)
  - `ServerStorage.Modules.{ChunkBuilder,Monsters.WindowMonster,Monsters.StareMonster}` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{VanController,VanCamController,UpgradeShopController,StareMonsterController,WindowMonsterController}` (modified/created)
  - `Workspace.DeliveryVan` / `VanDrive` (modified: deformable joints, cameras, shutters removed, DriverSeat network fix)
- **Verification:** Play Solo verified `22/22` streetlamps, `8/8` utility poles, `30/30` guardrails, `21/21` posts/signs/barrels, `1826/1826` trees solid (`0/467` grass); guardrail launched at `25`, lamp bent `22.0°` at `32` & snapped at `60`, tree bent `7.3°` at `70`; `DriverSeat` ownership/driving verified; `FrontPassengerSeat`-only window cover hint & controls verified; `RepairZoneStep`, `RepairZone`, and `RepairAll` verified; zero console or `AntiExploit` errors; saved **`The game part`** **Version 224**.

---

## 2026-11-21  ERiplatki (via Antigravity)  EGated Van Prompts, `[C]` Switch Prompt, Unanchored Cargo, `[G]` Drop & 4s Grace (`The game part` v226, v227)
- **Summary of Changes:**
  - **Gated Van Prompts & `[C] Switch seat` (`VanDrive`, `PromptUIController`, `DeliveryVan.CabDetail.CamMonitorRig.CamBtn1`):**
    - Replicated door states (`FrontDoorOpenL`, `FrontDoorOpenR`, `SlideDoorOpen`, `RearDoorsOpen`), tightened interior bounds (`|X| <= 4.15`), server-gated cab & rear `SeatPrompt`s, removed duplicate `CamBtn1.ProximityPrompt`, tagged `CycleCamPrompt` as `CabInterior`, hid `DriverControl`/`WindowSwitch`/`CabInterior`/`CabSeat`/`RearSeat`/in-van `PickupBoxPrompt` unless inside or matching door is open, and added dynamic `[C] Switch seat` override when seated looking at another seat (`DeliveryVan.SwitchSeat`).
  - **Unanchored Physics Cargo, Chute Clog Removal & Anti-Tunneling (`ChuteService`, `PackageService`, `ShiftController`, `VanDrive`):**
    - Removed the 3-second floor weld that jammed the chute at 8 E boxes; added `"CargoBox"` collision group (`Density = 0.01`, `Friction = 0.55`, `Elasticity = 0.02`, up to 23 loaded) and `syncUnanchoredBoxes` (`0.25s` tracking marking tumbled-out boxes `DroppedBox = true`).
    - Eliminated van physics jitter and random box phasing by matching `InVan` box network ownership to the current `DriverSeat` occupant (resetting to auto when dropped) and running a lockstep `Heartbeat` door-aware containment pass (keeps `InVan` boxes inside closed walls/doors while leaving open `RearDoors`/`SlideDoor` unobstructed).
  - **`[G]` Drop Package Anywhere (`PackageService:ReturnOrDropCarried`, `ShiftController`):**
    - Removed the 20-stud van teleport so `[G]` (plus clickable bottom-center `[G] DROP PACKAGE` HUD button) drops carried boxes 4 studs ahead (`DroppedBox = true`) outdoors, or inside (`InVan = true`) when inside the cargo bay.
  - **4-Second Open Door / Window Monster Grace (`WindowMonster`, `WindowMonsterController`, `CargoMonster`, `DoorMonster`):**
    - Added `WindowThreatOpenGrace` (`WindowThreatDuration = 4.0`, skips banging/cracking glass), `CargoThreatOpenGrace`, and `DoorThreatOpenGrace`: leaves a 4-second counter/close window before attacking/breaching immediately at `4.0s`.
- **Studio Paths Modified:**
  - `Workspace.DeliveryVan.VanDrive` & `DeliveryVan.CabDetail.CamMonitorRig.CamBtn1` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{PromptUIController,ShiftController,WindowMonsterController}` (modified)
  - `ServerScriptService.Server.Services.{ChuteService,PackageService}` (modified)
  - `ServerStorage.Modules.Monsters.{WindowMonster,CargoMonster,DoorMonster}` (modified)
- **Verification:** Play Solo verified `[E] Open door` / `[F] Drive` gating, `[C] Switch seat` override, `23` unanchored boxes loaded cleanly, `14/14` matched driver network owner with `0/14` falling out during 38 studs/s turns, `[G]` outdoors drop (`DroppedBox = true`), and 4-second open-door/window grace behavior with zero console errors; saved **`The game part`** versions **226** and **227**.

---

## 2026-11-21  ERiplatki (via Antigravity)  EP.A.R.A.L.L.A.X. Terminal Death Screen, Persistent Revives & Death-in-Van Fixes (`The game part` v229, v234, v235)
- **Summary of Changes:**
  - **DOORS-Inspired CRT Death Screen (`DeathService`, `DeathScreenController`, `NetDefs`, `ServiceList`, `ControllerList`, 6 Monster Modules):**
    - Disabled `Players.CharacterAutoLoads = false`, added `DeathReport` & `ReviveRequest` (`NetDefs`), tagged lethal kills across `WindowMonster`, `ChaseMonster`, `DoorMonster`, `ForestHunter`, `StareMonster`, and `PorchMonster`, and tracked monster repels/evasions via `MonsterService` / `DeliveryVan` attributes.
    - **~5-Second Biometric Signal-Loss Intro (`Phase0Intro`):** Original oscilloscope sequence replacing skull art  Efades CRT (`0.45s`), unfolds box (`0.42s`), animates 10 ECG frames slowing `84 -> 02 -> 00 BPM // FLATLINE` (`2.63s`), expands crimson flatline bar, and folds shut (`0.45s`).
    - **`Phase1Terminal` & Turbo-Typing:** Horizontal (`0.22s`) + vertical (`0.38s`) PowerShell unfold typing cause of death + spaced blank lines + monster-specific Survival Protocol tip; clicking or pressing `[Space]`/`[Enter]` engages turbo typing (`3` chars/frame) rather than snapping instantly.
    - **Cascaded 4-Tab Overview (`Phase2Overview`):** Unfolds top-left to bottom-right (`0.14s` stagger): `[TAB 01] // SHIFT_METRICS.LOG` (ASCII parcel), `[TAB 02] // VAN_TELEMETRY.SYS` (ASCII van + upgrades/hull), `[TAB 03] // THREAT_DOSSIER.DAT` (entity ASCII art), `[TAB 04] // RECOVERY_OPS.EXE` (flatline ECG, **`REVIVE AT VAN`**, **`MAIN MENU`**, **`RESTART FROM ZERO [X/N]`**).
  - **Persistent Revives, Developer Free Revives, `addrevives`, Main Menu & Restart Vote (`DataService`, `DeathService`, `ShiftService:ResetEverythingToZero`, `Cmdr`):**
    - Added `Revives = 3` to `ACCOUNT_TEMPLATE` (`ProfileStore` `Clockwork_Acc_v1`, `Account_<userId>`), stored `accountProfiles`, exposed `GetRevives`/`SetRevives`/`AddRevives`, and replicated `StoredRevives`.
    - Developers (`Config.Cmdr.Admins`, `game.CreatorId`, `UserId <= 0`) revive free (`REVIVE AT VAN [DEV FREE | X]`); regular players spend 1 stored revive (blocked at `0`), with `AntiExploitService:NotifyTeleport` beside `DeliveryVan`. Added Cmdr `addrevives <amount> [players]` (`giverevives`, `revives`).
    - Wired `MAIN MENU` teleport (`TeleportService:TeleportAsync(124598324996118, { player })`) and unanimous all-player `RESTART FROM ZERO` calling `ShiftService:ResetEverythingToZero`.
  - **Fixed Mid-Entry Floating Crouch Pose & Broken Van Seats on Death (`VanDrive`, `VanController`, `VanAnimController`):**
    - Added `VanDrive.cleanupPlayerVanState` on `Humanoid.Died`, `CharacterRemoving`, and `CharacterAdded` (destroys lingering slide/seat welds, restores seats/collisions/`Massless`, clears seat/switch attributes, treats `Health <= 0` occupants empty), added per-character `charConns` + stale-character guards in `VanController`, and gated seated poses in `VanAnimController`.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.NetDefs` (modified)
  - `ServerScriptService.Server.Services.{DeathService,DataService,ShiftService,MonsterService}` & `ServiceList` (created/modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{DeathScreenController,VanController,VanAnimController}` & `ControllerList` (created/modified)
  - `ServerStorage.Modules.Monsters.{WindowMonster,ChaseMonster,DoorMonster,ForestHunter,StareMonster,PorchMonster}` (modified)
  - `ServerScriptService.Cmdr.Commands.{addrevives,addrevivesServer}` (created)
  - `Workspace.DeliveryVan.VanDrive` (modified)
- **Verification:** Play Solo verified `Phase0Intro` -> `Phase1Terminal` (`p1OpenDur = 0.62s`) -> cascaded 4-tab `Phase2Overview`, `addrevives` persistence (`3 -> 11 -> 3`), `VoteRestart` full reset (`Cash = 0, UpgEngine = 0, DmgFront = 0`), and dying in `DriverSeat` -> revive -> re-sitting in `LockFirstPerson` with zero console errors; saved **`The game part`** versions **229**, **234**, and **235**.

---

## 2026-11-21  ERiplatki (via Antigravity)  EDiegetic Right-Wrist Courier PDA (`PARALLAX_WRIST_OS v4.2`, `[M]`) (`The game part` v237)
- **Summary of Changes:**
  - **Networking, Persistence & Stats (`NetDefs`, `DataService`, `DeathService`):**
    - Added `WristAction` (`RateLimitPerSec = 16`, `MinInterval = 0.03`) and `WristState` (`S2C`); extended `DataService` `ACCOUNT_TEMPLATE` with `PersonalCash` and `Settings` (`FOV = 70`, `ViewBobbing = true`, `CameraShake = true`, `VanStartThirdPerson = false`, `MasterVolume = 0.85`, `MusicVolume = 0.8`, `SFXVolume = 0.9`) + `GP_*` entitlements and getters/setters; added `DeathService:GetPlayerRunStats`.
  - **3D Wrist Rig & Server Logic (`WristService`, `ServiceList`):**
    - Welds a 4-part massless non-collidable `ParallaxWristPDA` device onto the player's right forearm, streams `WristState`, handles `SetOpen`, `UpdateSetting`, `BuyProduct`, `BuyPass`, `PromptGamePassPurchaseFinished`, and applies gamepass perks (`HazardSuit` -> `MaxHP = 125`; `CourierBoots` -> `PassStaminaBonus = 25`). *(Note: `SUPPLY_PRODUCTS`/`SUPPLY_PASSES` currently use placeholder `ProductId = 0` / `PassId = 0` for Studio testing until published IDs are set.)*
  - **Bottom-Right CRT Menu, Arm Raise & Camera/Setting Hooks (`WristMenuController`, `ControllerList`, `AtmosphereCameraController`, `VanController`, `CarryAnimController`):**
    - **`[M]` Toggle & Cursor Handling:** Docks `WristTerminalGui` in the bottom-right quadrant with `Modal = true` so the cursor is unlocked while live gameplay remains interactive, temporarily switches `CameraMode` to `LockFirstPerson` (`LocalTransparencyModifier = 0` on right arm), raises the 3D PDA (higher if `CarryingPackage`, while `CarryAnimController` yields `st.R`), plays amber scanline + `PhosphorSweep` boot unfold, restores the exact prior `CameraMode` and zoom distance on close, and auto-closes on death or monster grab.
    - **3 Tabs (`Page_Status`, `Page_Settings`, `Page_Supply`):** Live stats + threat-reactive ASCII ECG heartbeat + `[DEV FREE]` badge; persistent `FOV` (`70 E00`), `ViewBobbing`, `CameraShake`, `VanStartThirdPerson`, and `MasterVolume` (`0% E00%`) wired into `AtmosphereCameraController` & `VanController:SetChaseCam`; Supply Store for Team Cash, Personal Cash, Revive packs, and Gamepasses.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.NetDefs` (modified)
  - `ServerScriptService.Server.Services.{WristService,DataService,DeathService}` & `ServiceList` (created/modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{WristMenuController,AtmosphereCameraController,VanController,CarryAnimController}` & `ControllerList` (created/modified)
- **Verification:** Play Solo verified `PDA=true parts=4 coll=0 notMassless=0`, `[M]` open (`LockFirstPerson`, `ltm=0.0`, 3 tabs), live Settings/Pass (`FOV=85`, `Van3P=true`, `MaxHP=125`), exact zoom restore (`Classic`, `zoomDist=12.5`) on close, 3rd-person `DriverSeat` entry (`CamMode=Classic`, `CamType=Scriptable`), and zero script errors; saved **`The game part`** **Version 237**.

---

## 2026-11-21  ERiplatki (via Antigravity)  ECross-Place `Credits` Currency, Corporate Tax & Property Damage Fines (`The game part` v240 & `THE horror driving game` v52)
- **Summary of Changes:**
  - **Shared Cross-Place Economy (`Clockwork_Acc_v1` `SchemaVersion = 2`):** Unified persistent `Credits` (`LobbyCurrency` + `LastSettlement`) across both Studio places in Universe `10777912870`.
  - **Corporate Tax, Property Fines & Untaxed Carryover (`The game part` v240):**
    - **`ReplicatedStorage.Shared.TaxConfig` & `ServerScriptService.Server.Services.TaxService`:** Taxes **only** new run earnings (`90%` base Team Cash tax cap `98%`; `80%` base New Personal Cash tax cap `88%`), leaving brought-in `Credits` (`BroughtInPersonalCash`) completely untaxed (`0%` tax carryover loop). Run-wide crew property-damage surcharges (capped `+8.0%`) track unique damaged objects via `VanDamageService` (`TaxFinedKey` dedup + `"barricade"`): `Traffic` `+0.60%`, `Wreck` `+0.40%`, `Lamp` `+0.35%`, `Prop` `+0.20%`, `Tree` `+0.15%`, published via `RunDamageTaxAdd`, `RunDamagedObjects`, `RunTeamTaxRate`, `RunPersonalTaxRate`.
    - **Idempotent Settlement & UI/Store Integration (`DataService`, `DeathService`, `DeathScreenController`, `WristService`, `WristMenuController`, `ShopService`, `PersonalUpgradeController`):** `TrySpendPersonalCash` spends `NewEarned` first before deducting `BroughtIn`; settlement commits once per run on `MainMenu`, unanimous `VoteRestart` (before clearing cash/fines), or `OnPlayerReleasing` (reviving never pays out). Itemized breakdown rendered in `DeathScreenGui`, `$Safe/$New` split + live tax rates shown in `WristTerminalGui`, Personal Cash fallback enabled in `ShopService`/`PersonalUpgradeController`. Added Cmdr `addpersonalcash` & `adddamagefine`.
  - **Main Menu Hub `Credits` & Corporate Settlement Statement (`THE horror driving game` v52):**
    - **`DataService`, `CurrencyService`, `PartyService`, `CurrencyController`, `NetDefs` (`CurrencyState`, `DismissSettlement`):** Fixed missing `accountProfiles[userId]` & `onPlayerAdded` load check, synced `leaderstats.Credits`, flushes profiles (`FlushPlayer`) before `TeleportToPrivateServer`, renders `CreditsFooterLabel` (`CREDITS: $X  //  UNTAXED CARRYOVER`) across all 5 `Workspace.MenuCluster` screens + `Screen_Main.AccountLedgerBox` + `[ RECEIPT ]` button, and auto-opens `LobbySettlementGui` when returning with an unseen `LastSettlement`. Added Cmdr `setcredits`.
- **Studio Paths Modified/Created:**
  - **`The game part` (`placeId: 93445054108906`):** `ReplicatedStorage.Shared.TaxConfig` (created); `ServerScriptService.Server.Services.{TaxService,DataService,VanDamageService,DeathService,WristService,ShopService}` & `ServiceList` (created/modified); `StarterPlayer.StarterPlayerScripts.Client.Controllers.{DeathScreenController,WristMenuController,PersonalUpgradeController}` (modified); `ServerScriptService.Cmdr.Commands.{addpersonalcash*,adddamagefine*}` (created).
  - **`THE horror driving game` (`placeId: 124598324996118`):** `ReplicatedStorage.Shared.NetDefs` (modified); `ServerScriptService.Server.Services.{DataService,CurrencyService,PartyService}` & `ServiceList` (created/modified); `StarterPlayer.StarterPlayerScripts.Client.Controllers.CurrencyController` & `ControllerList` (created/modified); `ServerScriptService.Cmdr.Commands.{setcredits,setcreditsServer}` (created).
- **Verification:** End-to-end Play Solo verified across both places: `SchemaVersion 1->2` migration (`$1000 -> BroughtIn=1000`), live fines (`Traffic`+`Lamp`+`Prop` -> `WSAdd=0.0115`, `WSTeam=0.9115`, `WSPers=0.8115`), UI readouts across `WristTerminalGui`/`PersonalUpgradesGui`/`DeathScreenGui`, `Revive` keeping `$1000` (no double payout), `VoteRestart` settling `$1183 TOTAL`, `$0` new earnings yielding `+$0` untaxed carryover, real `VanImpact` on `Infra_Guardrail_Straight` incrementing & deduplicating fines, and `THE horror driving game` loading `Credits = 1183` across all 5 `MenuCluster` footers + `LobbySettlementGui` (`AcknowledgeBtn` dismissal) and live Cmdr `setcredits` updates; zero errors from new/edited scripts (one pre-existing `SettingsController:89` `MouseSensitivity` error in lobby place); saved **`The game part`** **Version 240** and **`THE horror driving game`** **Version 52**.

---

## 2026-11-21  Ejusthyne1205 (via Antigravity)  EFixed Flashlight R6 Animation Rig Detachment Bug
- **Root Cause Found:** When equipping the `Flashlight` tool, `StarterPlayer.StarterCharacterScripts.Animate` played legacy R6 `ToolNoneAnim` (`182393478`) at `Enum.AnimationPriority.Idle`  Ewhich is higher priority than `WalkAnim` (`108167055712897`) and `RunAnim` (`114255023516337`) at `Enum.AnimationPriority.Core`. Because `182393478` bakes a `Torso` (`RootJoint`) identity keyframe `(0,0,0)`, it wiped `RunAnim`/`WalkAnim`'s `RootJoint` lean/offset to zero while leaving `Left Hip`, `Right Hip`, and `Left Shoulder` translated for the leaned torso (`Left Hip TPos = (-0.79, 0.76, -0.20)`), visibly detaching and twisting limbs off the body while walking/sprinting with the flashlight. Also noticed the `IsSprinting` immediate-transition hook at the bottom of `Animate` was placed after the `while Figure.Parent ~= nil` loop (unreachable).
- **Summary of Changes:**
  - **`StarterPlayer.StarterCharacterScripts.Animate`:**
    - Skipped legacy `toolnone` (`182393478`) when holding `"Flashlight"` so `WalkAnim` and `RunAnim` keep full `RootJoint`, leg, head, and left-arm integrity.
    - Moved the `charPlayer:GetAttributeChangedSignal("IsSprinting")` listener above the `while Figure.Parent ~= nil` loop so instant sprint transitions actually bind.
  - **`StarterPlayer.StarterPlayerScripts.Client.Controllers.FlashlightController`:**
    - Added `stepFlashlightArmPoses` on `RunService.PreSimulation` (for every player in co-op) that smoothly blends **only** `Right Shoulder.Transform` (`~86°` forward + subtle torso-lean compensation during sprinting and soft breathing sway) while holding `"Flashlight"` on foot, cleanly yielding to `CarryingPackage`, `WristMenuOpen`, seated van poses, and death  Ewithout ever touching `RootJoint`, hips, `Left Shoulder`, or `Right Shoulder.C0`.
- **Studio Paths Modified:**
  - `StarterPlayer.StarterCharacterScripts.Animate` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.FlashlightController` (modified)
- **Verification:** Live-verified in Play mode numerically and visually (`flashlight_sprint_fixed`): `ToolNoneAnim` no longer plays; `WalkAnim` (`RootJoint TPos=(0.03,-0.16,-0.03)`) and `RunAnim` (`RootJoint TPos=(0.00,-0.29,-0.33), TRot=(26.2°,0.2°,3.0°)`) remain 100% intact while `Right Shoulder` holds cleanly forward (`88°` walk / `103°` lean-compensated sprint, `TPos=(0,0,0)`); screenshot confirmed clean connected R6 sprinting silhouette with forward flashlight beam and **zero console errors**. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`Animate`, `FlashlightController`) in Team Create!


---

## 2026-11-21  Ejusthyne1205 (via Antigravity)  EBlender PBR Van Service Bay Remake & Studio Integration
- **Summary of Changes:**
  - **Custom 5-Module Industrial Blender Remake (`assets/blender/VanServiceBay.blend` & `VanServiceBay_Complete.glb`):**
    - Replaced the old blocky Roblox-primitive `VanUpgradeStation` visuals and `WarehouseDecor.VanStationDetail` with a complete 5-module game-ready PBR industrial garage bay modeled at exact 1:1 stud scale (`< 20k` tris per mesh) with a custom packed `1024ÁE024` 4-map PBR atlas (`ColorMap = rbxassetid://116690947947527`, `RoughnessMap = rbxassetid://97496512744914`, `MetalnessMap = rbxassetid://101362728639107`, `NormalMap = rbxassetid://120690578710341`):
      1. `ServiceBay_Deck` (`7,152` tris): 8 bolted diamond-plate steel deck panels, smooth beveled steel drive-on approach ramp, sunken cast-iron oil drainage trench with 34 grate bars, 10 recessed Runway LED bezels, hazard curbs, rear rubber dock bumpers, and contoured wheel-stop chocks.
      2. `ServiceBay_HeavyLiftGantry` (`12,980` tris): 4 beveled H-beam hydraulic lift columns with bolted baseplates, safety-lock ladder teeth, chrome cylinders, tucked swing arms, column-mounted finned hydraulic power-pack, open-web Warren-truss steel overhead gantry, rolling crimson chain-hoist trolley with hook, and 4 high-bay work lamps.
      3. `ServiceBay_EntrancePortal` (`4,636` tris): lattice-braced gunmetal portal columns, entrance bollards, electrical conduit, hanging hazard clearance bar, backlit 3D `"VAN SERVICE BAY"` header, and 3 curved gooseneck barn lamps.
      4. `ServiceBay_DiagnosticTerminal` (`3,104` tris): sculpted 1980s roll-around CRT diagnostic cart on 4 swivel casters with lower oscilloscope/battery shelf, push handle, slanted switchboard with 3 amber-lit switches & E-STOP, deep CRT glare-visor bezel, and desk lamp.
      5. `ServiceBay_WorkshopProps` (`10,340` tris): crimson rolling tool cabinet, 4-high sculpted 5-lug van tire stack + leaning spare, 3 ribbed 55-gallon oil drums on spill pallet with rotary hand pump, 4 caged halogen tripod floodlights, crimson hydraulic engine hoist, and V-twin air compressor.
  - **Live Studio Integration (`Workspace.StartArea.VanUpgradeStation.BlenderServiceBay`):**
    - Aligned all 9 imported PBR `MeshPart`s cleanly onto Bay Origin `(78.88, 1.90, 349.67)` inside `Workspace.StartArea.VanUpgradeStation` so `MapService.captureDepotParts()` automatically relocates the entire bay with the Factory Depot between shifts.
    - Set visual `MeshPart`s to `Anchored = true, CanCollide = false`, added clean primitive invisible colliders (`ServiceBayColliders`, including smooth `DriveOnRampCollider` wedge and open-doorway column/prop boxes), styled the 4 emissive glow meshes (`*2`) as rich warm retro-amber / warm tungsten `Neon`, and added 4 warm bay `SpotLight`s (`ServiceBayLights`).
    - Preserved 100% of existing gameplay hooks (`DockingPad` + `GarageAudio` ProSoundEffects sounds, `DockingZone`, all 10 `RunwayLEDs` centered inside the sculpted steel bezels, and `TerminalConsole.ScreenPart` with `ShopPrompt` + retro-amber `StandbyScreenGui` raycast-aligned flush inside the new CRT visor with zero clipping).
- **Studio Paths Modified/Created:**
  - `Workspace.StartArea.VanUpgradeStation.BlenderServiceBay` (created: 9 PBR `MeshPart`s + `ServiceBayColliders` + `ServiceBayLights`)
  - `Workspace.StartArea.VanUpgradeStation.TerminalConsole.ScreenPart` (aligned flush inside CRT bezel & restyled `StandbyScreenGui`)
  - `Workspace.StartArea.VanUpgradeStation.DockingPad` (hidden `Transparency = 1`, `CanCollide = true`, `GarageAudio` preserved)
  - Removed replaced old blocky geometry from `Workspace.StartArea.VanUpgradeStation` and `Workspace.StartArea.WarehouseDecor.VanStationDetail`.
- **Verification:** Live Play-mode tested: swept `Blockcast` (`RespectCanCollide = true`, `11.0W ÁE9.5H` from `X = 40` to `X = 84`) confirmed `100%` unobstructed drive-in clearance through the portal and 4-post lift; `DeliveryVan` docked cleanly on `DockingPad` (`Pos = (79.07, 2.35, 349.54)`), triggering `10/10` `RunwayLEDs` to switch Red ↁEEmerald Green `(40, 240, 100)` inside the sculpted bezels; `ShopPrompt` (`Enabled = true`) & `GarageAudio` (`2` sounds) verified intact; visual Play-mode `screen_capture` confirmed lighting, CRT alignment, and docked van framing with **zero console errors**. Studio returned cleanly to `Edit` mode.

---

## 2026-11-22  ERiplatki (via Antigravity)  EEncounter Pacing Director, Staggered Monster Spawns & Porch Lurker Fix (`The game part` v256)
- **Root Causes Found:**
  1. **Long Wait + Simultaneous 3-Monster Pileups:** All 6 road/van monsters ticked independent timers (`42 E4s` of pure high-speed driving `>= 20 E8 studs/s`) with zero shared pacing coordination, so cautious driving stretched the opening wait into minutes and then several monsters hit `0` on the same stretch of road simultaneously.
  2. **Porch Lurker (`PorchMonster`) Never Spawning Naturally:** `OnDropoffPadSpawned` armed houses during `Prep` (or stops ahead), got wiped on the next frame while leaving `_armedHouses[houseId] = true` permanently burned, and never cleared an old `"Lurking"` house when the crew moved to the next stop.
- **Summary of Changes:**
  - **Central Encounter Pacing Director (`ServerScriptService.Server.Services.MonsterService`):**
    - Added a shared `Director` (`deps.Director`) enforcing a short `14 E8s` calm start per shift, preventing overlapping road/van threats (`Window`, `Door`, `Gremlin`, `Stare`, `Cargo`, `PhantomSemi`, `Chase`), applying a **`14 E1s` breathing-room gap** after each encounter (tightening by `1.5s/shift` down to `8 E4s`), and maintaining a **3-monster anti-repeat ring buffer** (`< 75s`) so every monster gets fair rotation without starving others.
  - **Staggered & Accessible Monster Timers (`ServerStorage.Modules.Monsters.*`):**
    - Tuned initial delays, cooldowns, and driving speed gates so threats appear steadily during normal driving (all gated by `TryClaimRoadThreat`): `WindowMonster` (`16s` / `26 E2s`), `GremlinMonster` (`18 E8s` / `28 E4s`, `MinDriveSpeed = 16`), `PhantomSemiMonster` (`20 E0s` / `34 E2s`, `MinDriveSpeed = 18`), `DoorMonster` (`22s` / `28 E4s`, `MinDriveSpeed = 16`), `CargoMonster` (`24 E6s` / `30 E6s`, `MinDriveSpeed = 14`), `StareMonster` (`26 E8s` / `32 E0s`).
    - Kept **`HitchhikerMonster`** rare (`75 E15s` / `80 E25s`, `MinDriveSpeed = 38`), gated only by `Director.CanSpawnHitchhiker()` so it never overlaps `PhantomSemi`/`Chase`.
  - **Fixed `PorchMonster` Natural Spawning (`ShiftService` & `PorchMonster`):**
    - Exposed `ActiveHouseId` in `ShiftService:GetMonsterContext()`.
    - Cached streamed pads in `_knownPads` (cleaned on `OnDropoffPadDespawning`), cleared `_armedHouses` on shift end, cleared stale `"Lurking"` state when `ActiveHouseId` advances, and rolled `SpawnChance = 0.60` cleanly for each active delivery stop once streamed in.
- **Studio Paths Modified:**
  - `ServerScriptService.Server.Services.{MonsterService,ShiftService}` (modified)
  - `ServerStorage.Modules.Monsters.{WindowMonster,DoorMonster,GremlinMonster,CargoMonster,StareMonster,PhantomSemiMonster,HitchhikerMonster,PorchMonster}` (modified)
- **Verification:** Play Solo verified all updated `Config` tables across all 8 monster modules, `VanReady = true`, and zero game-script errors in `get_console_output`; stopped Play cleanly and saved **`The game part`** **Version 256**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EDoor-Ripper True Rip-Out & Backward Road Drag Overhaul (`The game part` v257)
- **Root Cause Found:** `DoorMonster._triggerRip` previously wrote `hrp.CFrame` and velocity only on the Server while the local client owned `HumanoidRootPart` physics inside the enclosed cab, causing cab collisions and client ownership to leave the driver inside the van while the Door-Ripper drifted away alone.
- **Summary of Changes:**
  - **Server World-Space Drag & Collision-Free Extraction (`ServerStorage.Modules.Monsters.DoorMonster`):**
    - Extended `RipSeconds` to `3.15s` (`0.45s` lunge/grab + `2.70s` rip-out & `52`-stud drag backward along the road/left shoulder), raycasting exact road ground height (`sampleRoadGroundY`) at extraction time (`t = 0.45s`) and replicating `DoorRipOriginPos`, `DoorRipDir`, and `DoorRipDistance` on `DeliveryVan`.
    - Cleanly unseats the driver, applies temporary `VanSeat` collision group + `Massless = true` (`setCharDragPhysics`) so the cab doorframe never snags the body, calls `AntiExploitService:ExemptMovement` + `NotifyTeleport`, deals `35` HP lethal-capable damage (`LastThreatSource = "DoorMonster"`), and restores `Default` collision group, `Massless = false`, and `PlatformStand = false` on drag completion or reset.
  - **Client-Owned Drag, Claw Lock & Horror Camera (`StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController`):**
    - Drives the local victim's `HumanoidRootPart` cleanly out through the open driver doorway (`0.45s E.72s`) and drags them on their back along the asphalt (`0.72s E.15s`) before tossing them backward (`finishLocalDrag`) so they scramble up ~55 studs behind the coasting van.
    - Moves `Monster3_DoorRipper` in world space backward along the asphalt with alternating stomping legs, footstep/scrape SFX, and ichor/dust puffs while locking both clawed hands (`handLWorld`/`handRWorld`) onto the victim's chest/shoulders (visible to both victim and co-op spectators).
    - Keeps first-person shock-glance camera aimed up at the Door-Ripper's crimson eyes/jaw with heavy asphalt-scraping tremor and pulsing crimson vignette for the full drag (`isLocalRipVictim`).
- **Studio Paths Modified:**
  - `ServerStorage.Modules.Monsters.DoorMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController` (modified)
- **Verification:** Play Solo seated `DriverSeat` test (`doormonster rip`): verified clean extraction at `t = 0.9s` (`seat = false`, `dragAttr = true`, `hp = 125 -> 90`, `dStart = 11.5`, `y = 3.1`, `cg = VanSeat`), smooth drag to `dStart = 52.2` (`dVan = 46.5`) at `t = 2.7s`, and clean release at `t = 3.8s` (`dStart = 59.2`, `dVan = 53.5`, `plat = false`, `cg = Default`) with zero console or `AntiExploit` errors; saved **`The game part`** **Version 257**.

### Follow-up same date  EDoor-Ripper 1st-Person Deep-Forest Leg Drag, Flailing-Arms Animation & Fight-Back Kick QTE (`The game part` v259)
- **Summary of Changes:**
  - **First-Person Lock Throughout Extraction & Forest Drag (`VanController`, `DoorMonster`, `DoorMonsterController`):**
    - Sets `DoorRipDragging = true` before breaking `SeatWeld` and skips `setFirstPersonLock(false)` in `VanController.leaveVanCamera` while dragging; `DoorMonsterController` maintains `CameraMode = LockFirstPerson` with visible first-person arms, legs, and torso (`LocalTransparencyModifier = 0`, `Head = 1`) and restores `Classic` cleanly on escape or release.
  - **Deep-Forest Drag Vector & Lethal Stakes (`DoorMonster`):**
    - Changed drag vector to veer off the left highway shoulder deep into the woods (`(-flatRight * 0.90 - flatLook * 0.43).Unit`) across **`205` studs** (`DragSpeed = 19.5` studs/s, `RipSeconds = 11.8s`, initial `-25 HP` rip damage + lethal deep-forest maul if dragged all `205` studs without escaping), dynamically raycasting terrain/forest floor height (`sampleRoadGroundY` / `sampleClientGroundY`).
  - **Leg-Drag + Flailing-Arms Procedural Animation (`DoorMonsterController`):**
    - Positions the victim face-up (`+74°` pitch, feet pointing toward the Door-Ripper) and drives canonical R6 `Motor6D.C0` (`CANONICAL_R6_C0`) post-Animator via `RunService.Stepped` on every client: gripped `Right Leg` held extended into the Door-Ripper's claws, free `Left Leg` kicking/bracing (and snapping violently into the monster's face on every QTE kick), and both arms flailing/clawing frantically in front of your face trying to grab passing ground/roots.
    - Door-Ripper stomps backward hunched low into the trees with both claws physically clamped around the victim's `Right Leg` ankle/shin, recoiling on kicks and tumbling away into the forest on `"KickedOff"`.
  - **Look-at-Monster `"Fight Back"` `ProximityPrompt` & 5-Key Kick-Off QTE (`MonsterService`, `DoorMonster`, `DoorMonsterController`):**
    - Mounted `DoorRipFightBackPrompt` (`[E] Fight Back`) on `DoorRipperPromptAnchor`, enabled strictly when the dragged victim looks directly at the Door-Ripper (`LookVector` dot `>= 0.50`).
    - Triggering opens a retro-amber `KickQTEFrame` with a randomized 5-key sequence (`Q`, `E`, `R`, `T`, `Space` + gamepad/touch) and a `1.75s` per-key bar (`0.14s` trigger debounce so the opening `[E]` press never fails key #1). Each hit fires `"KickStep"` (staggering drag speed down to `3` studs/s for `0.65s` + kick animation/ichor burst); wrong key/timeout fires `"KickFail"` (`1.45×` speed surge + `-8 HP` before re-enabling the prompt); completing all 5 fires `"KickFree"` to boot the Door-Ripper off (`"KickedOff"`) and drop the player cleanly onto their feet.
- **Studio Paths Modified:**
  - `ServerScriptService.Server.Services.MonsterService` (modified: passes QTE action string through `DoorMash`)
  - `ServerStorage.Modules.Monsters.DoorMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{DoorMonsterController,VanController}` (modified)
- **Verification:** Play Solo confirmed `LockFirstPerson` held through extraction & drag (`rArm=0.0, lArm=0.0, rLeg=0.0, head=1.0`, `faceUpY = 0.96`), active flailing arms (`rArmY = +0.75` above torso, `flailing = true`), look-away vs look-at prompt gating (`enAway = false, enLook = true`), `KickStep` stagger & `KickFree` `"KickedOff"` escape restoring exact `CANONICAL_R6_C0` (`restoredR = true, restoredL = true`, `cam = Classic`, `plat = false`), zero console errors; saved **`The game part`** **Version 259**.

### Follow-up same date  EDoor-Ripper Chained Circular `ProximityPrompt` Fight-Back & Non-Lethal Drag Damage (`The game part` v261)
- **Summary of Changes:**
  - **Chained Native `ProximityPrompt` Fight-Back Sequence (`PromptUIController`, `DoorMonsterController`):**
    - Removed the separate `KickQTEFrame` 2D HUD GUI completely and extended `PromptUIController` with a `CustomRingProgress` attribute that smoothly tints the circular prompt ring from crimson `(235, 58, 48)` to gold `(245, 212, 102)` for live countdowns on the standard circular template.
    - Triggering `[E] Fight Back` now chains 5 fresh `ProximityPrompt`s (`DoorRipFightBackPrompt`, `Exclusivity = AlwaysShow`, `2.25s`/letter) positioned around the Door-Ripper's chest/head with randomized non-repeating letters (`Q`, `E`, `R`, `T`, `C` / gamepad / touch) and labels `Kick! (1/5)`..`Kick Off! (5/5)`.
    - Enforced `ProximityPromptService.Enabled = true` throughout dragging, kept `canPrompt = true` once a combo starts (`qteStage >= 1`), handled both `Triggered` and direct `InputBegan` with a `0.16s` `qteStepLockUntil` debounce so keypresses work reliably even when `PlayerModule` sinks keys, and moved `playCue` above `failFightSequence` after console verification caught a nil call on timeout.
  - **Non-Lethal Periodic Drag Damage & Forest Survival (`DoorMonster`):**
    - Removed fatal `ForestMaulDamage` and added `applyNonLethalDamage` enforcing `MinSurviveHealth = 10` (`RipDamage = 15`, periodic `DragTickDamage = 6` every `1.6s`, `KickFailDamage = 6`, replicated `DoorRipDamageSeq` for red screen/camera scrape cues). Reaching the full `205`-stud forest drag drops the injured driver alive into the woods (`"IT DROPPED YOU DEEP IN THE FOREST! FIND YOUR WAY BACK TO THE ROAD!"`) instead of instant death.
- **Studio Paths Modified:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{PromptUIController,DoorMonsterController}` (modified)
  - `ServerStorage.Modules.Monsters.DoorMonster` (modified)
- **Verification:** Play Solo verified `KickQTEFrame` gone, Stage 0 (`[E] Fight Back`) -> Stage 1 -> `2.4s` timeout fail (`hp: 110 -> 96`, non-lethal) -> retry Stage 0 -> Steps `1..5` rendering exact letters (`R`, `C`, `Q`, `R`, `T`) on `CircularPrompt_DoorRipFightBackPrompt` -> `KickedOff` (`hp = 94`, `alive = true`, `CameraMode = Classic`, `PlatformStand = false`, `CollisionGroup = Default`), plus non-lethal end-of-drag forest drop (`hp = 90`, `alive = true`), with zero game-script console errors; saved **`The game part`** **Version 261**.

---

## 2026-11-22  Ejusthyne1205 (via Antigravity)  ERoundabout Centerpiece Dead Tree Landmark
- **Summary of Changes:**
  - **`ServerStorage.Modules.ChunkBuilder`:**
    - Added `ROUNDABOUT_TREE_CANDIDATES` (`Prop_DeadTree_A`, `DeadTree_01_Fork`, `DeadTree_02_Spire`, `DeadTree_04_Twin`, `DeadTree_05_Snag`, `DeadTree_06_Crook`  Eexcluding wide/leaning `Prop_DeadTree_B` and `DeadTree_03_Leaner`) and validated `roundaboutTreeNames` in `ensureInit()`.
    - Updated `ChunkBuilder.BuildRoadChunk` under `elseif cell.Kind == "Roundabout" then` to compute `plinthTopY = roadPart.Position.Y + roadPart.Size.Y * 0.5` dynamically, spawn 1 deterministic upright dead tree centered on the octagonal stone planter plinth (`scale = 0.80..0.95`, random Y rotation, sunk `0.5` studs into `plinthTopY`, `collideOverride = false` so `Default` convex-hull bounds never snag the van, `TrafficService` cars, or hold-`V` chase-cam raycasts, `castShadowOverride = true`), surround the trunk base with 2 E tight non-collidable `Prop_DeadGrass_Cluster` tufts (`radius = 2.2..3.4`, `scale = 0.45..0.65`) plus a 40% chance of 1 `Prop_BrambleBush_Dead` (`radius = 2.2..3.2`, `scale = 0.45..0.60`), all registered via `addAssetToRecord` for automatic chunk pooling/despawning.
    - Offset the roundabout landmark `addLampLight` cleanly beside the lower trunk (`r = 4.5`, `Y = 9.5`, `Range = 60`, `Brightness = 2.35`) so the light is never trapped inside the trunk and silhouettes the tree for approaching drivers.
- **Studio Paths Modified:**
  - `ServerStorage.Modules.ChunkBuilder` (modified)
- **New Dependencies:** None (uses existing `ReplicatedStorage.Assets.MapModels.HorrorKit_Props` templates and `ChunkBuilder` object pool).
- **Verification:** Live Play-mode tested across 6 generated `Roundabout` cells from `ProceduralRoadGraph`: every roundabout spawned `1` allowed upright tree (`Prop_DeadTree_A`, `DeadTree_01_Fork`, `DeadTree_04_Twin`, `DeadTree_06_Crook`, `botY = 3.76` cleanly rooted into `plinthTopY = 4.26`, `CastShadow = true`) + `2 E` grass tufts (`0 E` bramble, `maxR <= 3.34` inside the stone plinth), all `CanCollide = false` / `CanQuery = false`, `light = (r=4.50, y=9.50)`; `ChunkBuilder.ReleaseChunk` verified `stillParented = 0` across all 5 released chunks; Play-mode `screen_capture` confirmed clean rooting, zero plinth overhang, and moody silhouette lighting with zero game-script console errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`ChunkBuilder`) in Team Create!

---

## 2026-11-22  ERiplatki (via Antigravity)  EDoor-Ripper Camera Unlock Fix, Fog Barrier Entry, Cargo Monster Brawl, Dashboard Gremlin Crawl/Breach & Window Monster Hit-Away Overhaul (`The game part` v263)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Door-Ripper First-Person Camera Exit Fix (`DoorMonsterController`):**
    - Fixed getting trapped in first person after a drag: `VanController.setFirstPersonLock(true)` had locked `CameraMinZoomDistance = 0.5` and `CameraMaxZoomDistance = 0.5` before extraction, which `DoorMonsterController` previously restored even when switching back to `Enum.CameraMode.Classic`. Added `releaseDragCamera` restoring `CameraMode = Classic`, `CameraMaxZoomDistance = 128`, a `0.05s` `CameraMinZoomDistance = 9 -> 0.5` zoom-out pulse, `CameraOffset = Vector3.zero`, full `LocalTransparencyModifier = 0` cleanup across all parts/accessories, and `DoorRipDragging`/`CharacterAdded` failsafes.
  - **Back Fog Barrier Collision Relocation & Deep-Mist `FogMonster` Interaction (`MapService`, `FogMonster`):**
    - Moved `BackFogWall_L/R` (`CanCollide = true`) in `MapService.ensureBackFogBarrier` from `Z = +4` (in front of the mist curtains) back behind `BackFogSheet_4` (`Z = +62`), letting on-foot players walk past `BackFogSheet_1..4` deep into the fog without hitting an invisible front wall. Updated `FogMonster._getBarrierZ()` to read `BackFogSheet_1_L`/`R`, extended active mist tracking to `dist >= -60`, and pushed spawned `FogWardenPos` ahead inside the fog when deep inside.
  - **Backdoor / Cargo Monster Brawl & Kick-Out Overhaul (`VanDrive`, `PromptUIController`, `MonsterService`, `CargoMonster`, `CargoMonsterController`):**
    - Suppressed `RearHandleL`/`R` door-toggle prompts during `"Rattling"`, `"Wrecking"`, and `"Tackled"` so `[E]` never toggles the doors mid-fight, added hinge-rattle and automatic door burst-open on `"Wrecking"` / slam-shut on `"Repelled"`, and added a native custom circular `ProximityPrompt` (`CargoFightPrompt`) mounted on the monster's torso.
    - Added full floor-grounded (`Y = 1.04`) cargo-bay loop: `"Rattling"` -> bursts open doors & leaps inside (`"Wrecking"`), scurrying between live `DeliveryBox` instances (`CargoTargetBoxPos`), smashing boxes (`CargoSmashSeq`) with flying cardboard debris splinters -> `[E]` tackles it (`"Tackled"`) sliding it back toward the open doorway as `CargoFightProgress` climbs (with local R6 punch animations) -> finisher kick (`CargoKickReady` -> `"KickedOut"`) launching it tumbling out the back onto the asphalt and awarding `MonstersEvaded`.
  - **Dashboard Gremlin Hood Crawl, Swerve Whip & Windshield Breach Overhaul (`GremlinMonster`, `GremlinMonsterController`):**
    - Overhauled `"Active"` into a `15s` belly-flat hood crawl facing the windshield (`GremlinCrawlProgress` `0..1`, `GremlinGrip` `1..0`) with live angular-velocity swerve whipping (`AssemblyAngularVelocity.Y` lifts the spine/hind legs into mid-air and whips them left/right while front claws cling onto `Cab.Hood`).
    - Failing to swerve/brake it off before `CrawlProgress = 1` triggers `"BreachWindshield"` (`0.65s`, `DmgWindshield >= 85` + 28-piece glass shard burst) -> `"CabChaos"` (`4.5s` stalling the van via `VanStunned = true`, non-lethal `12` HP scratch, multi-waypoint dashboard scrambling) -> `"EscapeRun"` (`2.6s` clearing stall, vaulting back out through the broken windshield onto the road and sprinting into the woods).
  - **Window Monster `2s` Broken Timer, Hit-Away Counterplay & Co-op Low Lap-Crawl Assist (`NetDefs`, `MonsterService`, `WindowMonster`, `WindowMonsterController`, `VanAnimController`):**
    - Reduced broken-window breach grace (`WindowBrokenL`/`R == true`) to **`2.0s`** (`BrokenWindowSeconds = 2.0`), added `WindowHit` (`NetDefs`/`MonsterService`) alongside `[Z]`/`[X]` cover while hiding `WindowSwitch`/`CabSeat` prompts during active threats (`PromptUIController`).
    - Added role/speed-aware `[E]` / `ButtonX` smash-away counterplay (`WindowFightProgress`, `WindowHitSeq`, monster stagger/pushback): **Passenger** deals full-power strikes on `"R"` and `"L"`; **Driver** deals weaker one-handed side hits while moving (`>= 8` studs/s, `DriverMoving`, keeping one hand on the wheel and camera focused on the road) and full-power hits when stopped (`DriverStopped`).
    - Added `VanAnimController` seated combat poses including **`PassengerAssistL`** (crawling `-1.25` studs low across the driver's lap/legs to reach and punch out `SideGlassL` without obstructing the driver's forward windshield view).
- **Studio Paths Modified:**
  - `ReplicatedStorage.Shared.NetDefs`, `Workspace.DeliveryVan.VanDrive`
  - `ServerScriptService.Server.Services.{MonsterService,MapService}`
  - `ServerStorage.Modules.Monsters.{FogMonster,CargoMonster,GremlinMonster,WindowMonster}`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{DoorMonsterController,PromptUIController,CargoMonsterController,GremlinMonsterController,WindowMonsterController,VanAnimController}`
- **Verification:** Play Solo end-to-end verified: Door-Ripper QTE `KickStep` x4 + `KickFree` unlocked `CameraMode = Classic`, `CameraMaxZoomDistance = 128`, `CameraMinZoomDistance = 0.5`, `camDist = 4.19`; `BackFogBarrier` verified `BackFogSheet_1_L` non-colliding with `BackFogWall_L` `+53` studs behind and `FogWardenLayer = 3` + `FogFlash` scatter working deep inside fog; `CargoMonster` verified `Rattling` -> `Wrecking` (`bayPos = (-1.75, 2.59, 8.60)`, `doorsOpen = true`) -> `Tackled` -> `KickedOut` -> clean reset; `GremlinMonster` verified belly-flat crawl (`torsoFlatUpDotDeg = 14°`), swerve leg-whip lift (`3.82 -> 4.23`), `BreachWindshield` (`DmgWindshield = 85`), `CabChaos` (`VanStunned = true`), `EscapeRun` (`VanStunned = false`) -> reset; `WindowMonster` verified `2.00s` broken-window breach, `DriverMoving` vs `DriverStopped` vs `PassengerAssistL` (`headY = 8.58` vs driver eye `10.97`, `2.39` studs clearance below driver sightline) with **zero** game-script console errors. Stopped Play Solo and saved **`The game part`** **Version 263**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EWindow Monster Left-Click Keybind & Seated/Bay/Hood Monster Animation Overhaul (`The game part` v267)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Window Monster Left-Click Keybind & Zero `[E]` / Flashlight Interference (`VanDrive`, `PromptUIController`, `FlashlightController`, `WindowMonster`, `WindowMonsterController`):**
    - Rebound Window Monster counter-attacks from `[E]` to **`MouseButton1`** (`Left Click`, plus gamepad `ButtonR2` / `ButtonX`), ignoring clicks over active `GuiButton` UI elements, triggering `VanAnimController:TriggerWindowStrike(side, predRole)` for zero-latency client feedback, and updating HUD / server prompts to `SPAM LEFT CLICK`.
    - Suppressed exterior cab door prompts (`DoorHandleL`/`R`) and click-triggered Flashlight toggles while a seated Window Monster threat is active (`WindowThreatSide` `"L"`/`"R"`), and guarded `doorPrompt.Triggered` on `VanDrive` so fighting never opens or toggles cab doors mid-struggle.
  - **Window Monster Seated Boxing & Assist Overhaul (`VanAnimController`):**
    - Added `c0PosOffsetWorld` to `Channel`, `solveR6Limb`, and `computeR6C0Rot` plus `winHandTipL`/`winHandTipR` attachments, `applyWindowStrike`, `evalPunchCurve` (3-phase wind-up/snap/recoil curve), and `VanAnimController:TriggerWindowStrike(side, role)` with 4-hit combo cycling and server echo deduplication.
    - Lowered `winStrikeL`/`R` targets onto shoulder/chest height (`seat + 2.05`) instead of aiming at the cab roof, added an active raised boxer guard between hits (`1.15s` window), dynamic `wfCF` torso twist/lunge, `DriverMoving` right-hand wheel preservation with one-handed side strikes, and `PassengerAssistL` low lap-crawl console bracing (`2.60` studs below driver eye-line).
  - **Cargo Monster R6 Boxing Brawl & Rig Overhaul (`CargoMonsterController`):**
    - Upgraded `stepFighterLimbs` across `RootJoint`, `Neck`, `Right/Left Shoulder`, and `Right/Left Hip` (`CANON_C0`): holds an active crouch boxer guard during `"Tackled"`, launches a forward diving `"Tackle"` on `"Wrecking"`, cycles a 4-hit jab/cross/uppercut/shove combo with forward shoulder thrust and head stabilization, and finishes `"KickedOut"` with a Spartan front kick (`+0.58` forward hip thrust, `104°` extension) before cleanly restoring all joints to `CANON_C0`.
    - Improved `Monster5_Cargo` animations: alternating weight-shift handle pry (`Rattling`), arched wind-up -> squash-slam (`Wrecking`), directional punch-snap recoil (`Tackled`), and a `0.10s` chest-fold impact crumple before tumbling out the rear doors (`KickedOut`).
  - **Dashboard Gremlin Hood Claw Geometry & Swerve-Whip Fix (`GremlinMonsterController`):**
    - Fixed `Monster4_Gremlin` `ArmL`/`ArmR` pitch from `math.rad(45)` (which angled `-Y` limbs downward into the engine bay) to `math.rad(158)` (`±20°` crawl gait + swerve compensation), pivoting swerve-whips from the front shoulder-claw grip so front claws remain anchored atop `Cab.Hood` ahead of the torso while spine and hind legs lift (`+1.46` studs) and whip laterally (`±58°` yaw, `±46°` roll) in mid-air; corrected forward reach pitches in `BreachWindshield`, `CabChaos`, and `EscapeRun`.
- **Studio Paths Modified:**
  - `Workspace.DeliveryVan.VanDrive`
  - `ServerStorage.Modules.Monsters.WindowMonster`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{PromptUIController,FlashlightController,WindowMonsterController,VanAnimController,CargoMonsterController,GremlinMonsterController}`
- **Verification:** Play Solo verified: `WindowMonster` `DoorHandleL` prompt suppression (`true -> false -> true`), Flashlight click suppression (`flToggledWhileFighting = false`), `DriverStopped` 4-hit alternating/double punches at shoulder height (`maxL = 0.749..0.776`, `maxR = 0.749..0.811`, `tipRelY = 3.96..4.08`), `DriverMoving` left-only hits (`movMaxL = 0.594`, `movMaxR = 0`), and `PassengerAssistL` low lap-crawl (`assistMaxL = 0.803`, `assistMaxR = 0`, `2.60` studs below driver eye-line); `CargoMonster` native `CargoFightPrompt` loop (`Tackle` `0.903`, `Guard` `0.203`, 4-hit combo `0.684..0.822`, `Kick` `rHip = 0.612`, post-fight `CANON_C0` delta `0`); `GremlinMonster` forward claws (`ArmClaw_L_3_Tip` at `Z = -12.27, Y = 4.04` ahead of `Torso` `Z = -13.86`) and swerve leg lift (`+1.46` studs). Removed 2 redundant lines in `CargoMonsterController`, confirmed clean Play Solo boot (`get_console_output`: zero game-script errors), returned to `Edit`, and saved **`The game part`** **Version 267**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EHard Haymakers, Gremlin Windshield Shatter, Cargo Monster Counter-Attacks & Exterior Door-Prying, Wrist PDA Forearm Rotation (`The game part` v272)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Window Monster Same-Side Hard Haymakers & Live Contact FX (`VanAnimController`, `WindowMonsterController`):**
    - Removed cross-arm reach-over so strikes always slam with the window-side arm (Left arm on `"L"` for Driver & `PassengerAssistL`, Right arm on `"R"` for Passenger / solo Driver), keeping the opposite arm on the steering wheel or braced on the center console.
    - Rebuilt `evalPunchCurve` and `buildHaymakerTarget` into wide-arcing 3-move haymakers (looping cheek-crusher, overhand skull hammer-slam, jaw-breaking uppercut) with deep backswing coils, full-weight `wfCF` body slams, `+1.05` shoulder lunges, contact dwell, and live `WindowMonsterController:GetMonsterHeadPos()` tracking + 3D punch-impact sparks (`spawnPunchImpactBurst`) and stronger monster head-whip recoil.
  - **Dashboard Gremlin Windshield Bashing & Actual Shatter (`GremlinMonster`, `GremlinMonsterController`, `VanController`, `VanDamageService`):**
    - Capped `"Active"` crawl depth cleanly outside `Cab.Windshield` (`Z = -11.44`) so the Gremlin no longer clips through intact glass.
    - Extended `BreachWindshield` to `1.85s`: `0.00 E.15s` performs 3 violent exterior slams (`maxTorsoZ = -12.03`) progressively cracking `DmgWindshield` (`35 -> 65 -> 90`) with glass chips -> at `1.15s` sets `DmgWindshield = 100` and actually shatters `Cab.Windshield` open (`Transparency = 1`, `CanCollide = false`, hiding crack overlays until repaired) with a 36-shard explosion before diving cleanly through the broken frame.
  - **Cargo Monster Exterior Door-Prying, Empty-Bay Prowling, Brutal Haymakers & Counter-Attacks (`CargoMonster`, `CargoMonsterController`):**
    - Moved exterior `"Rattling"` out to `Z = 16.05+` (cleanly outside closed `RearDoors` at `14.69`), pacing side-to-side (`2.46` studs span) while reaching onto `RearHandleL`/`R` and straining backward to pry the doors open.
    - Added rotating empty-bay prowl/chase waypoints (`EmptyProwlInterval = 1.95s`) so the monster actively stalks players and prowls the bay even with 0 packages.
    - Added telegraphed wrench counter-attacks (`CargoCounterTelegraph`, `CargoCounterSeq`, `-14` HP damage + knockback + `-0.12` fight progress) during `"Wrecking"` and `"Tackled"`.
    - Upgraded player brawl punches to heavy full-body haymakers (`+0.98..1.04` shoulder thrust, auto-facing the monster, contact-range alignment, and `spawnCargoPunchSparks` impact bursts).
  - **Wrist PDA Forearm Pronation & Head Look-At (`WristMenuController`):**
    - Updated `updateArmPose` so opening `[M]` pronates/twists the right forearm (`+155°` Y) and angles the wrist in front of the chest (`+132°` X, `+10°` Y) so the outer `+X` glowing PDA screen turns directly toward the player's eyes (`dot` `-0.73 -> +0.69`), while tilting `Neck.C0` down `22.1°` toward the device when on foot and restoring cleanly on close.
- **Studio Paths Modified:**
  - `ServerScriptService.Server.Services.VanDamageService`
  - `ServerStorage.Modules.Monsters.{GremlinMonster,CargoMonster}`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{VanController,GremlinMonsterController,WindowMonsterController,VanAnimController,CargoMonsterController,WristMenuController}`
- **Verification:** Play Solo end-to-end verified: `GremlinMonster` exterior slams (`bashMaxTorsoZ = -12.03 < -11.44`, `bashDmgStages = [0, 35, 65, 90]`) followed by true windshield shatter (`postShatterDmg = 100`, `Transparency = 1`, `CanCollide = false`); `WindowMonster` `"L"` 3-hit haymakers (`maxL = 1.028..1.049`, `maxR = 0`); `CargoMonster` exterior rattling (`minRattleTorsoZ = 16.04`, `rattlePaceSpanX = 2.46`), empty-bay prowling (`emptyBayProwled = true`), brutal haymakers (`hayMaxL = 1.000`, `hayMaxR = 1.055`), telegraphed monster counter-attack (`sawTelegraph = true`, `counterFired = true`, `hpDamageTaken = 12.7`), and post-kick `CANON_C0` restoration (`maxPostDelta = 0`); `WristMenuController` PDA screen orientation (`dotBefore = -0.73 -> dotOpen = +0.69`, `neckTiltDeg = 22.1°`, `neckRestored = true`) with **zero** game-script console errors. Stopped Play Solo and saved **`The game part`** **Version 272**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EDeveloper Wrist `[ ADMIN ]` Menu, Remote Van (3 Perspectives & Live Wrist Feed), Cargo Spark Cleanup & Window Opposite-Hand Cross-Body Haymakers (`The game part` v277)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Cargo Monster Floating Orange Blocks Fix (`CargoMonsterController`):**
    - Imported `Debris` and `TweenService` at the top of `CargoMonsterController` and added `Debris:AddItem(sp, 0.22)` to `spawnCargoPunchSparks` so `CargoPunchSpark` neon parts tween and destroy cleanly after `0.18s` instead of remaining floating in the cargo bay.
  - **Window Monster Opposite-Hand Cross-Body Haymakers (`VanAnimController`):**
    - Switched seated Window Monster strikes back to the **opposite hand** (`Right` arm when fighting `"L"` as `DriverStopped` / `DriverMoving`, `Left` arm when fighting `"R"` as `Passenger` / solo `Driver`, while keeping `PassengerAssistL` low `-1.25Y` below driver sightline) so the near-window arm stays low on the steering wheel or lap and never obstructs first-person window vision.
    - Rebuilt `buildHaymakerTarget` and `wfCF` torso rotation for cross-body strikes routed through the chest/jaw band (`relY` clamped `1.62..2.18` below eye level) with opposite-hip windup coils, `+42°` across-chest torso whip, and `+1.25` shoulder lunges (`5.42 E.58` studs hand tip travel straight through the open window into `WindowMonsterController:GetMonsterHeadPos()`).
  - **Developer-Only Wrist `[ ADMIN ]` Tab & Command Deck (`WristService`, `WristMenuController`):**
    - Added a 4th tab **`ADMIN`** to `WristTerminalGui`, dynamically displayed (`0.241` width x 4 tabs) only for developers (`IsDeveloper == true`) while keeping the 3-tab layout (`0.32` width x 3 tabs) for regular players.
    - Added server-side `"RunCmdr"` and `"AdminQuickAction"` handlers in `WristService` plus a scrollable 3-column Command Deck in `Page_Admin` covering van flip/repair, full heal, flight, walk speed (`16`/`36`/`65`), team/personal cash, revives, traffic, and all 12 monster spawners & stages (`Clear All`, `Window L/R/Breach/Clear`, `Door Ripper/Rip/Repel/Clear`, `Cargo Spawn/Breach/Clear`, `Gremlin Hood/Cab/Clear`, `Chaser Spawn/Ram/Clear`, `Stare`, `Porch`, `Fog`, `Forest Hunter`, `Phantom Semi`, `Hitchhiker`).
  - **`Remote Van` Command & 3 Perspectives + Live Wrist Viewport Feed (`remotevan`, `remotevanServer`, `VanDrive`, `WristService`, `VanController`, `VanAnimController`, `WristMenuController`):**
    - Added `RemoteDriverUserId` authority on `DeliveryVan.VanDrive` (releasing motor brakes, assigning chassis/cargo network ownership, and accepting `VanControl` `"Pose"`, `"Horn"`, `"Headlights"`, `"CabLight"` when `DriverSeat` is unoccupied), `remotevan` / `rvan` Cmdr command (`remotevan [on|off|toggle|1|2|3|wrist|third|cab]`), and client `VanController` remote drive loop (`WalkSpeed = 0` movement lock so `WASD`/`Q`/`B`/`Shift`/`H`/`L`/`K` drive the van while `[V]` cycles perspectives `1 -> 2 -> 3 -> 1`).
    - Implemented all **3 Remote Van Perspectives**:
      1. **Perspective 1 (`1: WRIST CAM` / From Your Character's Perspective):** Keeps `workspace.CurrentCamera` on your character while rendering a live 3rd-person `ViewportFrame` van feed (`LiveVanFeedContainer` mirroring `DeliveryVan` + nearby environment geometry, excluding internal `SurfaceGui`/`WorldModel` descendants, with embedded mini dispatch strip, `FLIP VAN` button, and `TELEMETRY` `MPH` + `[Q] BOOST` HUD) directly on the Wrist PDA screen above the `VAN HULL %` readout.
      2. **Perspective 2 (`2: 3RD PERSON`):** Switches `workspace.CurrentCamera` to the van's 3rd-person chase camera behind `DeliveryVan`.
      3. **Perspective 3 (`3: INSIDE CAB`):** Switches `workspace.CurrentCamera` inside `DeliveryVan`'s driver cab at the driver's 1st-person eye position looking through the windshield over the animated steering wheel and gauges.
- **Studio Paths Modified/Created:**
  - `Workspace.DeliveryVan.VanDrive`
  - `ServerScriptService.Server.Services.WristService`
  - `ServerScriptService.Cmdr.Commands.{remotevan,remotevanServer}` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{CargoMonsterController,VanAnimController,VanController,WristMenuController}`
- **Verification:** Play Solo end-to-end verified: `CargoMonster` punch sparks (`sparkDuring = true`, `sparkAfter = false` after `0.30s`); `WindowMonster` opposite-hand cross-body haymakers (`Driver Side L` `RightHand = 5.42` studs travel to `minX = -6.74` while `LeftHand` stays on wheel; `Passenger Side R` `LeftHand = 5.58` studs travel to `maxX = +6.90` while `RightHand` stays on lap); `remotevan 1` (`RemoteUid = localPlayer.UserId`, `Seat = nil`, `WalkSpeed = 0`, `TabAdminVis = true`, `FeedVis = true`, `VanCloneParts = 1275`, `EnvParts = 416`), `remotevan 2` (`CamType = Scriptable`, `DistToVan = 34.2`), `remotevan 3` (`CamType = Scriptable`, `DistToDriverSeat = 2.61`), and `remotevan off` (`RemoteUid = 0`, `WalkSpeed = 16.0`, `CamType = Custom`) with **zero** game-script console errors. Stopped Play Solo and saved **`The game part`** **Version 277**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EChaser Post-Van Game-Ending Player Hunt, One-Handed Snatch, High-Air Ragdoll Throw & Upward Jaw-Slam Devour (`The game part` v278)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Post-Van Crew Ejection & Game-Ending `"HuntingPlayers"` State (`ChaseMonster`):**
    - When the Colossal Skinwalker Chaser swallows `DeliveryVan` (`"Swallowed"`, `VanSwallowed = true`), instead of immediately killing occupants inside the van and retreating into the woods, it ejects any crew members inside or near the van out onto the road (`+40..52` studs ahead), disables van collision while swallowed (`_setVanSwallowedCollision`), and transitions at `3.5s` into `ChaseState = "HuntingPlayers"`.
    - During `"ChasingPlayer"`, the Chaser crawls across the map in world space (`ChaseWorldPos`, `ChaseWorldLook`, `HuntCrawlSpeed = 58` studs/s) directly after the nearest surviving player on foot.
    - Upon closing within `HuntGrabRange = 24` studs, it enters `"GrabbingPlayer"` (`0.65s`, snatching the player with one giant hand `ChaseGrabHand = "L" | "R"` and lifting them off the ground) -> `"ThrowingPlayer"` (`1.40s`, hurling the player in a `+52`-stud high parabolic arc to `~70` studs altitude while tumbling end-over-end into the monster's upturned mouth at `huntPos + huntLook * 6.75 + (0, 18.85, 0)`) -> `"SlammingJaw"` (`0.85s`, violently slamming its jaws shut as the player drops inside, killing the victim with `LastThreatSource = "ChaseMonster"`, and continuing to hunt any remaining survivors until the entire crew is devoured).
  - **One-Handed Grab IK, Mid-Air Ragdoll Flailing, Skyward Open-Maw Gaze & Jaw Slam (`ChaseMonsterController`):**
    - Added world-space pursuit rendering (`smoothWorldPos`, `smoothWorldLook`) for `ChaseState == "HuntingPlayers"`, one-handed player snatch IK (`GrabbingPlayer` curling talons `-95°` around `ChaseVictimPos` while the other hand braces wide), explosive overhead throw release (`ThrowingPlayer` whipping the grabbing arm `+58` studs high and flinging fingers open `+48°`), and skyward open-mouth pose (`crawlPitch = 34°`, `headPitch = 52°` so `headCF.LookVector.Y = 0.998` points straight up at the sky with `jawOpen = 94°`), followed by a `0.08s` `94° -> 0°` jaw-slam snap (`SlammingJaw`) with throat-clutching hands, crunch/gulp audio, and swallow blackout.
    - Added `stepVictimRagdoll` (flailing R6 shoulder, hip, and neck `Motor6D` joints while airborne) and a dramatic third-person victim camera framing the one-handed grab, the high-altitude ragdoll fall looking straight down into the monster's gaping upturned jaws, and the final jaw slam.
- **Studio Paths Modified:**
  - `ServerStorage.Modules.Monsters.ChaseMonster`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController`
- **Verification:** Play Solo end-to-end verified via `chasemonster ram`: `sawSwallowedAlive = true` -> `sawChasingPlayer = true` -> `sawGrabbingPlayer = true (hand = L)` -> `sawThrowingPlayer = true (maxY = 70.3, ragdollDelta = 2.50 rad, headUpY = 0.998)` -> `sawSlammingJaw = true`, `diedOnJawSlam = true` with **zero** game-script console errors. Stopped Play Solo and saved **`The game part`** **Version 278**.


---

## 2026-11-22  ERiplatki (via Antigravity)  EChaser 5 Multi-Attack Finishers, Van Swallowed Persistence, Remote Van Driving Fix, Full-Prop Ramming Fix, Categorized Wrist Admin Dropdowns & Prop Spawner (`The game part` v285)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Chaser 5 Multi-Attack Finishers & Van Stays Disappeared After Being Eaten (`ChaseMonster`, `ChaseMonsterController`, `MonsterService`, `chasemonster`, `chasemonsterServer`, `DeathService`):**
    - Updated `_setVanSwallowedCollision` and added `_finishHuntKeepVanEaten()` in `ChaseMonster` (plus guarding `destroyChaser()` in `ChaseMonsterController`) so once `DeliveryVan` is swallowed (`VanSwallowed = true`), it remains completely invisible (`Transparency = 1`), non-collidable (`CanCollide = false`), and hidden away both while the Chaser hunts surviving players AND after the Chaser finishes a crew wipe  Eonly restoring `DeliveryVan` on Revive (`DeathService`), shift restart (`ResetEverythingToZero`), or `chasemonster clear`.
    - Implemented 5 distinct cycled/randomizable post-van Chaser finishers (`ATTACK_ROTATION = { "SkyDevour", "PalmSlam", "RipApart", "FastballThrow", "AsphaltDrag" }`, testable via `chasemonster <sky|slam|throw|rip|drag>`):
      1. **`SkyDevour`:** One-handed snatch -> high-air ragdoll toss -> 86° skyward open-jaw gaze (94°) -> jaw-slam devour.
      2. **`PalmSlam`:** 0.50s overhead raised-palm telegraph (player can dodge) -> colossal palm crash into asphalt spawning a crater; flattens players in `<= 11.5` studs or blasts dodgers in `11.5..24` studs (`-35` HP).
      3. **`FastballThrow`:** One-handed snatch + sidearm torso coil -> 115 studs/s horizontal ragdoll throw down the highway.
      4. **`RipApart`:** Two-handed horizontal lift in front of roaring skull -> violent opposite-arm yank separating R6 lower limbs (`Left/Right Hip`) from torso with a dark crimson-black void/mist burst and bone-snap audio.
      5. **`AsphaltDrag`:** Pins player face-down under one clawed hand and scrapes them along the asphalt while hauling forward (`0.95s`), then violently flings them behind (`0.65s`).
  - **Remote Van Physical Movement Fix (`VanDrive`, `VanController`):**
    - Fixed Remote Van not moving `DeliveryVan` when the developer is outside/away from the van: kept `chassis` physics ownership on the server during `RemoteDriverUserId ~= 0` (so client `SimulationRadius` / streaming throttling never freezes the van), relayed live remote `WASD`/`Q`/`B`/`Shift` inputs via `"RemoteDrive"`, and drove `Motor_*` / `Steer_*` constraints and chassis velocity on the server `RunService.Heartbeat` in `VanDrive`. Also prevented `VanController.refreshSeatState` from clearing `currentVan` while `remoteDriveActive == true`, and skipped `LayerCollector`/`ViewportFrame` descendants during `VanDrive` welding/unanchoring.
  - **Van Ramming & Wrecking Fix for All Props & Moving Sedans (`VanController`, `VanDamageService`, `ChunkBuilder`, `TrafficService`):**
    - Fixed `VanController`'s front ram probe box height bug (`CFrame.new(0, 2.5, -14.8)` was at `world Y = 8.26`, above all ground-level props and sedans!). Moved the probe box to bumper/grille height (`CFrame.new(0, -1.8, -15.0)`, size `(9.6, 5.4, 3.6)`) and lowered ram speed threshold to `18` (`15` server-side).
    - Fixed `ChunkBuilder.acquireAsset` setting `CanQuery = false` on non-colliding verge props/trees, allowed Remote Van drivers in `VanDamageService`'s `VanImpact` handler, and included `AdminSpawnedProps` and boulders/rocks/blinds in `VanDamageService.tryRamTarget` so mailboxes, guardrails, wooden fences, barrels, boulders, wrecks, and `TrafficSedan`s all wreck cleanly on impact.
  - **Wrist `[ ADMIN ]` Dropdown UI & Developer Prop Spawner (`WristMenuController`, `WristService`, `TrafficService`, `spawnprop`, `spawnpropServer`):**
    - Replaced the cluttered 42-button wall in `Page_Admin` with 4 clean categorized cards and interactive dropdown selector overlays (`1. MONSTERS & FINISHERS` with linked Monster + Action/Finisher dropdowns, `2. PROP SPAWNER`, `3. VAN & OPERATOR`, and `4. ECONOMY & RESOURCES`).
    - Added `WristService:SpawnAdminProp`, `TrafficService:SpawnAtCFrame`, and Cmdr command `spawnprop <kind> [count]` / `spawnprop clear` supporting 27 props/houses/traffic sedans spawned on the ground in front of the player or `DeliveryVan`.
- **Studio Paths Modified/Created:**
  - `ServerStorage.Modules.{ChunkBuilder,Monsters.ChaseMonster}`
  - `ServerScriptService.Server.Services.{DeathService,MonsterService,TrafficService,VanDamageService,WristService}`
  - `ServerScriptService.Cmdr.Commands.{chasemonster,chasemonsterServer}`
  - `ServerScriptService.Cmdr.Commands.{spawnprop,spawnpropServer}` (created)
  - `Workspace.DeliveryVan.VanDrive`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{ChaseMonsterController,VanController,WristMenuController}`
- **Verification:** Play Solo end-to-end verified: Remote Van drove `DeliveryVan` `17.29` studs (`-39.0,-179.9 -> -38.0,-197.2`); `spawnprop` + `VanImpact` wrecked `Mailbox`, `Guardrail`, `Fence`, `Barrels`, and `TrafficSedan` (`wrecked = true`); all 5 Chaser finishers (`sky`, `slam`, `throw`, `rip`, `drag`) transitioned cleanly with `VanSwallowed = true` (`Transparency = 1.0`, `CanCollide = false`); Wrist `[ ADMIN ]` categorized cards & dropdown buttons verified present; **zero** game-script console errors. Stopped Play Solo and saved **`The game part`** **Version 285**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EPhase 1 Release Polish: Custom Animations, Skull Bobblehead, Van Fuel & Gas Stations, Delivery Juice & Corporate Paystub (`The game part` v294)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Custom Player Animations & Flashlight Pitch Aim (`Animate`, `FlashlightService`, `FlashlightController`, `NetDefs`):**
    - Wired 6 custom AnimationIds (`Idle: 84570383049367`, `Falling: 122668571629696`, `Land: 80980401321728`, `Idle Hurt < 35 HP: 88633264181645`, `Walk Hurt < 35 HP: 109843810793603`, `Run Hurt < 35 HP: 127508779095743`) with smooth `< 35 HP` crossfade transitions and landing hook.
    - Added `FlashlightAim` (`C2S`) + `FlashlightAimPitch` attribute so teammates see each player's flashlight vertical aim pitch.
  - **Dashboard Skull Bobblehead & Cab Warning Telltales (`VanDrive`, `VanAnimController`, `DashController`):**
    - Registered `SkullBobbleJoint` on `CabDetail.Trinkets.Skull` driven by a 2nd-order spring-damper wobble reacting to forward acceleration, lateral G-forces, bumps, and shocks.
    - Wired `DashController` telltales (`Telltale0..8`, `DOOR`/`ENG`/`ALRT`) and `fuelSeg` bar to glow/flicker red on low health (`< 45`), open doors, low fuel (`< 20%`), or latched monsters.
  - **Van Gas / Fuel System & Gas Stations (`VanDrive`, `VanController`, `ChunkBuilder`, `MapService`, `ShiftService`, `WristService`, `WristMenuController`):**
    - Added authoritative `VanFuel` (`0 E00`) draining with speed & `[Q]` boost, empty-tank sputter speed cap, HUD Fuel Gauge + `LOW FUEL!` / `OUT OF GAS!` warnings, free `DepotFuelPump` in `StartArea`, procedural `GasStationLandmark` every 5 road spine steps (`SpineIndex >= 4 and % 5 == 0`) with hold-to-refuel `ProximityPrompt`s, and `RefillFuel` Wrist Admin action.
  - **Delivery Payday Juice & Corporate Paystub (`ShiftService`, `ShiftController`, `NetDefs`):**
    - Added `DeliveryFX` (`S2C`) for barcode scanner beep + cash chime + `+$120` popup + porch light flicker on drop-off, and `ShiftPaystub` (`S2C`) for a 4.6s animated counting Corporate Paystub modal at shift completion.
- **Studio Paths Modified:**
  - `ReplicatedStorage.Shared.NetDefs`
  - `StarterPlayer.StarterCharacterScripts.Animate`
  - `ServerScriptService.Server.Services.{FlashlightService,MapService,ShiftService,WristService}`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{DashController,FlashlightController,ShiftController,VanAnimController,VanController,WristMenuController}`
  - `Workspace.DeliveryVan.VanDrive`
  - `ServerStorage.Modules.ChunkBuilder`
- **Verification:** Edit-mode `loadstring` syntax check passed `14/14` scripts (`errors: []`); Play Solo verified `Animate` IDs (`84570383049367` / `122668571629696`), `< 35 HP` transition, `FlashlightAimPitch = 0.35`, `SkullBobbleJoint`, `VanFuel = 100`, `DepotFuelPump`, `6` `GasStationLandmark` spawns, `DeliveryFX` & `ShiftPaystub` (`PaystubModal`), and `0` game-script console errors. Stopped Play Solo and saved **`The game part`** **Version 294**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EPhase 2 Release Polish: Shift #1 Onboarding, Dispatch PA, 12-Monster Bestiary, Audio Signatures, Lightning, Cab Radio & Rare Highway Landmarks (`The game part` v296)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **12-Monster Field Guide / Bestiary (`BestiaryDefs`, `DataService`, `MonsterService`, `WristService`, `WristMenuController`, `NetDefs`):**
    - Created `BestiaryDefs` covering all 12 nocturnal threats (`WindowMonster`, `ChaseMonster`, `DoorMonster`, `ForestHunter`, `GremlinMonster`, `StareMonster`, `CargoMonster`, `PorchMonster`, `PhantomSemiMonster`, `FogMonster`, `HitchhikerMonster`, `MidnightTraffic`) with threat tiers and counterplay tips.
    - Added persistent `BestiaryUnlocked` storage in `DataService`, automatic unlock on surviving or dying to an encounter in `MonsterService` (`BestiaryUnlock` toast + `[ GUIDE ]` tab in `WristMenuController`), and `"Unlock All 12 Bestiary Entries"` Wrist Admin action.
  - **Shift #1 Guided Onboarding & Warehouse Dispatch PA (`ShiftService`, `ShiftController`, `NetDefs`):**
    - Added `OnboardingPanel` (4-step rookie checklist auto-hiding upon completion or Shift 2+) and `ClientOnboardingWaypoint` (`AlwaysOnTop` pulsing 3D `BillboardGui` guiding from Chute -> Van -> Stop #1 -> Porch Pad).
    - Added `DispatchPA` (`S2C`) + `DispatchPABanner` radio subtitle bar for Shift #1 Prep welcome and Shift #1 departure announcements.
  - **Audio Soundscape Overhaul, Shift 2+ Lightning & Cab Radio (`AudioController`, `VanAudioController`, `VanController`):**
    - Expanded `AudioController` horror silence cues (`PorchThreatActive`, initial `ChaseActive`), added rising-edge monster audio signatures, and added Shift 2+ distant `LightningFlashGui` + rolling `DistantThunder`.
    - Added rough-road `ChassisRattle` and a 4-channel `[R]` Cab Radio (`OFF`, `88.3 LO-FI`, `94.7 NUMBERS`, `101.9 DEAD AIR`) with monster static interference in `VanAudioController` (attached strictly via `Attachment` + `Sound`s) plus `[R] RADIO` button in `VanController`'s `SpeedoPanel`.
  - **Rare Highway Landmarks (`ChunkBuilder`, `ShiftController`):**
    - Added procedural `CoveredBridgeLandmark`, `PoliceRoadblockLandmark` (with `PoliceStrobeRed` / `PoliceStrobeBlue` alternating ~6 Hz flashers), and `BurningWreckLandmark` along highway spine cells with matching `BuildForestChunk` avoid-points.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.BestiaryDefs` (created)
  - `ReplicatedStorage.Shared.NetDefs`
  - `ServerScriptService.Server.Services.{DataService,MonsterService,ShiftService,WristService}`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{AudioController,ShiftController,VanAudioController,VanController,WristMenuController}`
  - `ServerStorage.Modules.ChunkBuilder`
- **Verification:** Edit-mode `loadstring` syntax check passed `12/12` scripts (`errors: []`); Play Solo verified `BestiaryDefs` (`12` entries, idempotent `UnlockBestiary`), `DispatchPA` & `BestiaryUnlock` remotes, `OnboardingPanel` + `ClientOnboardingWaypoint`, `Tab_Guide` / `Page_Guide`, `AudioController:TriggerLightning()`, `VanAudioController:CycleRadio()` (`VanRadioAudioEmitter` `Attachment`), `CoveredBridgeLandmark`/`PoliceRoadblockLandmark`/`BurningWreckLandmark` spawns, and `0` game-script/sound errors. Stopped Play Solo and saved **`The game part`** **Version 296**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EPhase 3 Release Polish: Dead Spectator CCTV, `[G]` Co-op Ping, Warehouse Leaderboard Wall, Rotating Shift Contracts, Roblox Badge Hooks & Lobby Credit Cosmetics (`The game part` v298)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Dead Spectator CCTV (`DeathScreenController`):**
    - Added **`SpectateBtn`** (`SPECTATE CCTV`) alongside `HUB LOBBY` in `TabRecoveryOps`, plus a grainy VHS `SpectatorOverlay` (`◁EREC // CCTV FEED`, `PARALLAX FLEET SURVEILLANCE`, `[< PREV]`, `[NEXT >]`, `[EXIT CCTV]`) cycling between alive teammates' bodycams and `DeliveryVan`'s Dashcam, Rear Cam, and Cargo Bay CCTV feeds.
  - **Co-op `[G]` Team Ping (`NetDefs`, `ShiftService`, `ShiftController`):**
    - Added `TeamPing` (`C2S`) & `TeamPingFX` (`S2C`) so pressing `[G]` (when not carrying a parcel) raycasts up to 450 studs and places a 6.5s color-coded 3D `BillboardGui` waypoint (`MONSTER`, `GAS`, `DROPOFF`, `VAN`, `ALERT`) with subtle ping audio for the whole crew.
  - **Warehouse Leaderboard Wall & 3 Rotating Shift Contracts (`MapService`, `ShiftService`, `DataService`, `WristService`, `WristMenuController`):**
    - Added physical `EmployeeLeaderboardBoard` (Top Highest Shift & Top Credits Earned backed by `OrderedDataStore` + in-server fallback) and `ShiftContractsBoard` in `StartArea` (`SurfaceGui`s that relocate with every Factory Depot).
    - Added 6-contract pool (`ZERO_DAMAGE`, `UNDER_TIME`, `FULL_CHUTE`, `SURVIVE_MONSTER`, `FUEL_DISCIPLINE`, `SURVIVE_CHASER`) rolling 3 rotating contracts per shift, awarding Team + Personal Cash bonuses on depot return, and mirrored in Wrist PDA `[ STATUS ]`.
  - **Roblox Badge Hooks & Lobby Credit Cosmetic Slots (`CosmeticDefs`, `DataService`, `ShiftService`, `WristService`, `WristMenuController`):**
    - Created `CosmeticDefs` with 10 cosmetics across `VanPaint`, `Horn`, and `Bobblehead` slots + 4 badge hooks (`FirstShift`, `ChaserSurvivor`, `Shift5`, `CleanDriver`).
    - Added `BuyOrEquipCosmetic` + `AwardBadgeHook` in `DataService`, wired badge triggers in `ShiftService`, and added `// LOBBY CREDIT COSMETICS` to Wrist PDA `[ SUPPLY ]`.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.CosmeticDefs` (created)
  - `ReplicatedStorage.Shared.NetDefs`
  - `ServerScriptService.Server.Services.{DataService,MapService,ShiftService,WristService}`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{DeathScreenController,ShiftController,WristMenuController}`
- **Verification:** Edit-mode `loadstring` syntax check passed `9/9` scripts (`errors: []`); Play Solo verified `CosmeticDefs` (`10` cosmetics), `EmployeeLeaderboardBoard` (`99` chars) & `ShiftContractsBoard` (`218` chars), `AwardBadgeHook` (`FirstShift`), `RecordShiftStats` + `GetLeaderboardData`, `BuyOrEquipCosmetic("Stock")`, `TeamPing` / `TeamPingFX` (`TeamPing_<UserId>`), `DeathScreenController:SetSpectating(true/false)`, and `0` game-script/sound errors. Stopped Play Solo and saved **`The game part`** **Version 298**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EWalkable Interactive Hub / Lobby Conversion (`THE horror driving game` v59)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Walkable Hub Free-Roam (`MainMenuController`, `HubLobbyController`, `ControllerList`):**
    - Converted `MainMenuController` so players spawn on foot in free-roam (`CameraType.Custom`, `IsTerminalOpen() == false`) with `Screen_Main` lit as an ambient 3D display, and added `EnterTerminal(screenName)` / `ExitTerminal()` to lock into the 3D screens only on demand.
    - Created `HubLobbyController` (`HubLobbyGui`) with `HubTopBar` (`PARALLAX HUB`, live Credits/Revives, quick-jump buttons `PLAY / DISPATCH`, `GARAGE`, `FIELD GUIDE`, `SETTINGS`), `StepBackBar` (`[ESC] STEP BACK TO HUB`), `HubGarageModal` (10 Lobby Credit cosmetics), and `HubDossierModal` (Career Stats, 4 Badges, 12-Monster Field Guide).
  - **Physical Hub Stations & Walk-In Departure Bay (`HubLobbyService`, `ServiceList`, `PartyService`, `DataService`):**
    - Created `HubLobbyService` spawning `HubDeparturePad` (walk-in boarding zone with 10s countdown -> `PartyService:LaunchCrew`), `DispatchTerminalPrompt` on `MenuCluster`, `HubGarageKiosk` (+ `VanUpgradeStation` prompt), `HubDossierKiosk` (+ `PersonalUpgradeStation` prompt), and `HubLeaderboardBoard` (`Employee of the Month` `SurfaceGui` backed by `OrderedDataStore` + in-server fallback).
    - Synced `CosmeticDefs`, `BestiaryDefs`, `BuyOrEquipCosmetic`, `GetHubSummary`, and `GetLeaderboardData` in `"THE horror driving game"` (`NetDefs`: `HubAction`, `HubState`).
- **Studio Paths Modified/Created (`THE horror driving game`, placeId 124598324996118):**
  - `ReplicatedStorage.Shared.{CosmeticDefs,BestiaryDefs}` (created)
  - `ReplicatedStorage.Shared.NetDefs`
  - `ServerScriptService.Server.Services.{DataService,PartyService}`
  - `ServerScriptService.Server.Services.HubLobbyService` (created)
  - `ServerScriptService.Server.Core.ServiceList`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.MainMenuController`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.HubLobbyController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`
- **Verification:** Edit-mode `loadstring` syntax check passed `10/10` scripts (`errors: []`); Play Solo verified `HubDeparturePad`, `HubGarageKiosk`, `HubDossierKiosk`, `HubLeaderboardBoard` (`101` chars), `DispatchTerminalPrompt`, walkable boot (`CameraType.Custom`, `IsTerminalOpen = false`), `EnterTerminal` -> `ExitTerminal` camera toggle, `HubLobbyGui` (`HubTopBar`, `HubGarageModal`, `HubDossierModal`, `StepBackBar`), and `0` errors in all Hub/Lobby scripts. Stopped Play Solo and saved **`THE horror driving game`** **Version 59**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EFix Shift Paystub Loop & Start Shift Button; Remove Roadside Gas Stations (`The game part` v299)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Fixed Depot Arrival Loop, Stuck Paystub & Missing Start Shift Button (`ShiftService`, `ShiftController`):**
    - Moved `CONTRACT_POOL`, `activeContracts`, `chaserSurvivedShift`, `prevChaseActiveForBadge`, and `rollActiveContracts` **above** `arriveAtDepotAndPrepNext()` in `ShiftService` (previously declared later in the file, causing `ipairs(activeContracts)` to error on `nil` before `phase = "Prep"` and `shiftNumber += 1` ran, which re-triggered `arriveAtDepotAndPrepNext()` every 0.25s).
    - Set `phase = "Prep"` immediately upon entering `arriveAtDepotAndPrepNext()`, wrapped contract/badge/leaderboard evaluation in `pcall`, and fired `ShiftPaystub` once with accurate totals.
    - Updated `ShiftController.showCorporatePaystub` with crisp dark header strip text (`ZIndex = 21/22`), `dismissBtn.Modal = true`, and clean `paystubToken` invalidation on dismiss.
  - **Removed Procedural Roadside Gas Stations (`ChunkBuilder`):**
    - Removed `getGasStationSide`, `buildGasStationLandmark`, and roadside gas station spawns/avoid-points in `ChunkBuilder` so refueling happens exclusively at the warehouse `DepotFuelPump` (which tops `VanFuel` to `100` in one hold and relocates with every Factory Depot).
- **Studio Paths Modified (`The game part`, placeId 93445054108906):**
  - `ServerScriptService.Server.Services.ShiftService`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController`
  - `ServerStorage.Modules.ChunkBuilder`
- **Verification:** Edit-mode `loadstring` syntax check passed `3/3` scripts (`errors: []`); Play Solo verified `gasStationCount = 0`, `DepotFuelPump` present (`RefuelPrompt`), `PaystubModal` clean auto-timeout (`modalAfterTimeout = false`, `DismissPaystubBtn.Modal = true`), `StartNextShiftBtn` visible & `ShiftAction("ToggleReady")` transition to `Active`, and `0` game-script console errors. Stopped Play Solo and saved **`The game part`** **Version 299**.

---

## 2026-11-22  ERiplatki (via Antigravity)  EIn-Menu Tutorial + Pulsing Diamond Hint, Tracker Destination Readout, Terminal Subtitles & Full Restart Position Reset (`The game part` v300)
- **Summary of Changes (`Riplatki (via Antigravity)`):**
  - **Moved Tutorial into Wrist Menu & Added Pulsing Orange Diamond Hint (`ShiftController`, `WristMenuController`):**
    - Removed the on-screen `OnboardingPanel` and `ClientOnboardingWaypoint` from `ShiftController`.
    - Added a minimal, background-free pulsing orange diamond indicator (`MenuHintFrame` / `MenuHintDiamond`) with soft periodic beep reading `> Press [M] to open menu` that hides once the player opens `[M]`.
    - Added `TutorialOverlay` inside `WristTerminalGui` (auto-shown on first `[M]` open) plus a `REPLAY TUTORIAL` button inside `Page_Settings` so players can revisit the tutorial anytime.
  - **Removed Floating Stop Billboard & Added In-Cab Tracker Destination (`ShiftService`, `ShiftController`):**
    - Removed the giant floating orange `StopBillboard` and `StopBeacon` from `ShiftService.refreshActiveStopVisuals` (keeping the porch `StopHighlight` and `DeliverPrompt`).
    - Added `TrackerDestBanner` onto `DeliveryVan.CabInterior.TrackerScreen.SurfaceGui.Screen` displaying the active stop number/address (or `NEXT FACTORY DEPOT`), distance in studs, and bearing (`^ AHEAD`, `<< LEFT`, `RIGHT >>`, `v BEHIND`).
  - **Terminal-Style Subtitles (`ShiftController`):**
    - Updated `DispatchPABanner` to be text-only (`BackgroundTransparency = 1`, no box/border) with monospace `> ` prefix, character-by-character streaming typewriter text, and blinking block cursor `▁E.
  - **Full Restart Position Reset (`MapService`, `ShiftService`):**
    - Updated `MapService:ResetForShift` to restore every `depotParts` part back to `INITIAL_DEPOT_ANCHOR_CF * entry.RelCF`, reset `currentDepotAnchorCF`, clear `ShiftGateBarrier`, and refresh `ChuteService` bindings.
    - Updated `ShiftService:ResetEverythingToZero` to reset `nextShiftMinSpine`, `currentDepot`, `gateActive`, `chaserSurvivedShift`, call `MonsterService:ResetAll()`, clear `AdminSpawnedProps`/`AmbientTraffic`, clear `CarryingPackage`, reset `VanSwallowed`/`VanFuel = 100`, run `prepareInitialShift()` before pivoting `DeliveryVan` back to `vanSpawnCF`, and re-roll Shift #1 contracts.
- **Studio Paths Modified (`The game part`, placeId 93445054108906):**
  - `ServerScriptService.Server.Services.{MapService,ShiftService}`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{ShiftController,WristMenuController}`
- **Verification:** Edit-mode `loadstring` syntax check passed `4/4` scripts (`errors: []`); Play Solo verified `hasOldOnboarding = false`, `hasOldWaypoint = false`, `hasDiamond = true`, `TutorialOverlay` & `ReplayTutorialBtn` present, `hasStopBillboard = false`, `hasStopBeacon = false`, `hasTrackerBanner = true`, `paTransparent = true` (`"> Terminal subtitle test.▁E`), and `VoteRestart` restored `DeliveryVan` to `(-58, 340)` with `VanFuel = 100`. Stopped Play Solo and saved **`The game part`** **Version 300**.


---

## 2026-11-22  Ejusthyne1205 (via Antigravity)  EBlender PBR Delivery Chute Remake & Studio Integration
- **Summary of Changes:**
  - **Custom 5-Module Industrial Blender Remake (`Assets/blender/DeliveryChute/DeliveryChute.blend` & `DeliveryChute_Complete.glb`, `24,940` total tris):**
    - Replaced all 49 old blocky `DeliveryChute` visual parts and all 227 old `WarehouseDecor.ChuteDetail` parts with 5 game-ready PBR industrial modules modeled at exact 1:1 stud scale (`< 20k` tris each) sharing a custom packed `1024ÁE024` 4-map PBR atlas (`ColorMap = rbxassetid://76026544590474`, `RoughnessMap = rbxassetid://104499466086806`, `MetalnessMap = rbxassetid://120063594056919`, `NormalMap = rbxassetid://119074167145903`):
      1. `DeliveryChute_FrameAndBay` (`4,880` tris): 4 sculpted H-beam columns with bolted baseplates & hazard collision boots, structural I-beam collar & mid-bracing, crossed tension rods with brass turnbuckles, loading bay deck with raised diamond-plate steel tire tracks, backing-in chevrons, rubber wheel-stop chocks, twin yellow tubular safety guardrails, and twin overhead bay work floodlights.
      2. `DeliveryChute_HopperAndTrough` (`8,448` tris): riveted heavy-plate weathered yellow steel hopper & pyramidal funnel with external stiffeners & hazard belt, recessed front plaque with 3D extruded retro-amber **`DELIVERY CHUTE`** / **`OPEN REAR DOORS // BACK IN`** signage, crowned cast-iron beacon guard cage wrapping the live `StatusLamp`, ribbed cobalt-blue side vibrator motor with pneumatic shaker ram, guillotine gate throat with dual crimson pneumatic cylinders & brass pressure gauge, brushed stainless-steel 11-roller discharge trough with hanging ribbed black rubber strip curtains, A-frame support legs, and twin amber lip alignment beacons.
      3. `DeliveryChute_CatwalkAndLadder` (`5,736` tris): upper diamond-plate steel maintenance catwalk with yellow OSHA handrails, twin caged work lamps, and a full circular OSHA caged service ladder (28 steel rungs + curved walk-through grab horns).
      4. `DeliveryChute_ControlCabinet` (`1,640` tris): NEMA-4 charcoal-slate control cabinet on bolted concrete plinth with sloped rain hood, recessed CRT telemetry bezel, shrouded indicator lamps, analog brass dial gauge, crimson mushroom E-STOP in yellow shroud, side lockout breaker lever, floor power cable junction, and tall armored vertical conduit mast.
      5. `DeliveryChute_CargoPallets` (`4,236` tris): slatted timber Euro-pallets on both sides stacked with taped/labeled corrugated boxes, slatted wooden crate, crimson parcel hand-truck dolly, spare stacked pallets, and twin front crash bollards.
  - **Live Studio Integration (`Workspace.StartArea.DeliveryChute.BlenderDeliveryChute`):**
    - Aligned all 9 imported PBR `MeshPart`s cleanly onto Chute Origin `(-124.00, 1.90, 342.00)` directly beneath `WarehouseDecor.OverheadFeed` inside `Workspace.StartArea.DeliveryChute` so `MapService.captureDepotParts()` automatically relocates the entire chute with the Factory Depot between shifts.
    - Set visual `MeshPart`s to `Anchored = true, CanCollide = false`, styled the 4 emissive glow meshes (`*2`) as warm retro-amber / warm tungsten `Neon`, built clean invisible primitive colliders (`ChuteColliders`  Eleaving a full `15.6`-stud-wide open backing lane and smooth sloped trough bed), and added warm bay `SpotLight`s + header/cabinet `PointLight`s (`ChuteLights`).
    - Preserved 100% of `ChuteService` gameplay bindings untouched (`ChuteMouth` at `(-110.30, 10.10, 342.00)`, `BoxSpawn` at `(-124.00, 17.41, 342.00)`, and live `StatusLamp` + `PointLight` inside the new top cast-iron beacon guard cage at `(-124.00, 33.41, 342.00)`).
- **Studio Paths Modified/Created:**
  - `Workspace.StartArea.DeliveryChute.BlenderDeliveryChute` (created: 9 PBR `MeshPart`s + `ChuteColliders` + `ChuteLights`)
  - `Workspace.StartArea.DeliveryChute.{ChuteMouth,BoxSpawn,StatusLamp}` (preserved & aligned)
  - Removed 49 old blocky visual parts from `Workspace.StartArea.DeliveryChute` and removed `Workspace.StartArea.WarehouseDecor.ChuteDetail`.
- **New Dependencies:** None (uses existing `ChuteService` bindings and `MapService` depot relocation).
- **Verification:** Live Play-mode verified: swept `Blockcast` (`RespectCanCollide = true`, `10.0W ÁE4.4H` from `X = -88` to `X = -110`) confirmed `100%` unobstructed backing lane; `DeliveryVan` backed cleanly onto the bay (`mouthLocal = (0.04, 1.57, 8.32)`), cycling `StatusLamp` through Red `(255,40,30)` (`idle`) ↁEOrange `(255,170,40)` (`doorsClosed`) ↁEEmerald Green `(60,255,90)` (`loading`) when rear doors opened, spawning & loading unanchored physics `DeliveryBox`es cleanly into `DeliveryVan` (`CARGO 5/24` verified visually in Play-mode `screen_capture`) with **zero console errors**. Studio returned cleanly to `Edit` mode.


---

## 2026-11-22  EMiah (via Antigravity)  EParking-Lot Horror Lobby, 20 Blender PBR Assets & Departure Van Boarding (`THE horror driving game`)
- **Summary of Changes:**
  - **20 Custom Blender PBR Lobby Models (`Assets/Lobby/LobbyKit.blend` + 4 compact `.fbx`/`.glb` packs + shared `1024ÁE024` PBR Atlas):**
    - Modeled, textured, visually inspected via Blender `look`, imported under personal account into `ReplicatedStorage.Assets.LobbyKit`, and scaled exact `1 / 0.28×` to Roblox stud scale:
      - **Pack 1 (Depot Shop Fronts):** `Lobby_ShopBay_VanSkins` (open service paint bay w/ rails & hazard bumpers), `Lobby_ShopBay_Items` (caged courier supply counter), `Lobby_ShopBay_Emotes` (walk-in locker & CRT lounge), `Lobby_GuardBooth` (gatehouse + raised barrier arm).
      - **Pack 2 (Shop Props):** `Lobby_Prop_PaintStation`, `Lobby_Prop_SupplyCounter`, `Lobby_Prop_EmoteBoomboxBench`, `Lobby_Prop_DepotBoardFrame`.
      - **Pack 3 (Lot Borders & Infrastructure):** `Lobby_Lot_StreetLamp`, `Lobby_Border_ChainFence` (angled barbed wire), `Lobby_Border_JerseyBarrier`, `Lobby_Prop_WheelStopAndCone`, `Lobby_Prop_SawhorseBarricade`, `Lobby_Prop_Dumpster`.
      - **Pack 4 (Forest & Watchers):** `Lobby_Watcher_Wendigo`, `Lobby_Watcher_Skinwalker`, `Lobby_Watcher_Stare`, `Lobby_Watcher_Lurker`, `Lobby_DeadTree_Tall`, `Lobby_DeadTree_Gnarled`.
  - **Full P.A.R.A.L.L.A.X. Lot 04 Foggy Parking-Lot Map (`Workspace.LobbyMap`):**
    - Built the wet-asphalt parking lot with 3 physical shop bays along a unified North Depot facade (including live paint-preview `ShowcaseVan` grounded inside the Van Skins bay), west-courtyard bolted steel Leaderboard & Field Guide boards, East Guard Booth + Route 09 Exit Gate Arch seamlessly connected to real `HorrorKit_Roads` (`Road_Straight`, `Road_Cracked`, `Road_DamagedRough` + guardrails, utility poles, streetlamps, and fogged highway wreck), barbed-wire chain-link fence & Jersey barrier perimeter with invisible anti-glitch containment walls, 12 glossy reflective wet puddles, 7 sodium-amber streetlamps (2 flickering), and 145+ mixed dead forest trees + woodland props outside the fence.
    - Created **6 painted Departure Van stalls** on the South row (`Bay_01..Bay_03` active with grounded `DepartureVan`s featuring real wooden/metal **rear cargo benches + 3 rear `Seat`s**, open rear doors, launch headlights, and overhead `BayStatusSign`s; `Bay_04..Bay_06` barricaded off as drop-in expansion stalls for scaling to 5 E vans later).
  - **Multi-Bay Departure Van Matchmaking & Shop Wiring (`NetDefs`, `HubLobbyService`, `HubLobbyController`):**
    - Added `BayAction` (C2S) and `BayState` (S2C) remotes to `ReplicatedStorage.Shared.NetDefs`.
    - Upgraded `HubLobbyService` to wire prompts onto all 3 shop bays (`VanSkinsPrompt`, `ItemsShopPrompt`, `EmotesShopPrompt`), mount live `Employee of the Month` Leaderboard & `DossierPrompt` on the courtyard frames, live-sync equipped `VanPaint` onto `ShowcaseVan` and the Host's `DepartureVan`, and run automatic walk-in boarding across all active bays (**1st player = Host in `DriverSeat`**, **players 2 E = open rear cargo benches** `BackSeat1..3`, Ready-Up / solo Start, Difficulty toggle [`STANDARD` / `HARDCORE` Coming Soon], Public/Private bay lock, Host auto-promotion on leave, and **5s Launch Sequence** with headlight flare, rear doors slamming shut, and `PartyService:LaunchCrew`).
    - Upgraded `HubLobbyController` with updated `HubTopBar`, retro-amber CRT `"COMING SOON"` preview modals (`HubItemsModal`, `HubEmotesModal`), and the inside-van **`LobbyBayHUD`**.
  - **Hidden Peeking Deep-Forest Watchers, Drizzle & Lobby Audio (`LobbyAtmosphereController`, `ControllerList`):**
    - Created and registered `LobbyAtmosphereController` driving the 4 hidden deep-forest watchers across 8 treeline trunk spots (staring directly at a watcher for `~2.2s` causes it to slowly slide back behind the trunk with a quiet rustle cue and relocate silently `12 E2s` later), light shelter-aware midnight drizzle, lamp flicker, eerie ambient audio (`4/4` official `ProSoundEffects` tracks), and 3D spatial Departure Van engine crank / V8 rev / door-slam launch SFX.
- **Studio Paths Modified/Created (`THE horror driving game`, placeId `124598324996118`):**
  - `ReplicatedStorage.Assets.LobbyKit` (created  E20 Blender PBR `MeshPart`s + `LobbyVanTemplate` + `HorrorKit_Roads`/`Infrastructure`/`Props`)
  - `Workspace.LobbyMap` (created  Efull parking lot, shops, 6 departure bays, highway, borders, puddles, forest & watchers)
  - `ReplicatedStorage.Shared.NetDefs` (modified  Eadded `BayAction`, `BayState`)
  - `ServerScriptService.Server.Services.HubLobbyService` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.HubLobbyController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.LobbyAtmosphereController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified  Eregistered `LobbyAtmosphereController`)
- **Repository Files Added/Modified:**
  - `Assets/Lobby/LobbyKit.blend`, `Lobby_Pack1..4.fbx`, `Lobby_Pack1..4.glb`, `LobbyKit_*.png/.jpg` (created)
  - `GAME_DESIGN.md`, `LESSONS.md`, `DEVLOG.md` (modified)
- **New Dependencies:**
  - Remotes (`NetDefs`): `BayAction` (C2S), `BayState` (S2C).
  - Replicated `DepartureVan` attributes: `BayIndex`, `BayOccupiedCount`, `BayLocked`, `BayDifficulty`, `BayLaunching`, `BayCountdown`, `BayHostUserId`.
  - 20 personal-account Blender PBR meshes + 4 shared PBR textures imported into `ReplicatedStorage.Assets.LobbyKit` (remember to grant the group/universe asset permissions in Creator Dashboard before public release!).
- **Next Steps / Known Issues:**
  - Verified live via Edit-mode screenshots (`Lobby_Final_Showcase`) + Play Solo (`5/5` scripts syntax OK, `Loaded=true Ready=true Failed=nil`, `LobbyAmbientAudio=4/4 loaded`, `Prompts: VanSkins/Items/Emotes/Dossier/LeaderboardDisp=true`, `Bay_01` walk-in auto-seated Host into `DriverSeat`, `LobbyBayHUD` displayed, `ToggleLock` -> `BAY: LOCKED`, `HostStartNow` -> headlights `Brightness=4.6`, rear doors shut, spatial `BayEngineStart`/`BayEngineRev` playing, `LeaveBay` cleanly reset bay to `0/4`, `Watchers=4`, zero errors from lobby scripts). Studio returned cleanly to `Edit` mode.
  - Remember to **Commit Drafts** (`NetDefs`, `HubLobbyService`, `HubLobbyController`, `LobbyAtmosphereController`, `ControllerList`) in Team Create and save/publish **`THE horror driving game`**.

## 2026-11-22  Ejusthyne1205 (via Antigravity)  EFixed Covered Bridge & Rare Road Landmarks Spawning Sideways Across East-West Roads
- **Root Cause Found:** `getRareLandmarkKind` and `buildRareHighwayLandmark` in `ServerStorage.Modules.ChunkBuilder` computed road orientation via `ProceduralRoadGraph.DirVector(cell.Dir)`, but `RoadCell` has no `.Dir` field (it uses `cell.Mask` and `cell.YawDeg`). Because `cell.Dir` was always `nil`, `DirVector(nil)` defaulted to North-South `(0, 0, -1)`  Ecausing `CoveredBridgeLandmark` on every East-West road cell (`cell.Mask == E + W`) to spawn rotated 90° perpendicular to the road with its solid 62-stud `BridgeSideWall`s blocking the highway, and causing `PoliceRoadblockLandmark` / `BurningWreckLandmark` to offset down the middle of East-West lanes instead of onto the shoulder. Additionally, `BridgePost`/`BridgeSideWall` at `sx = ±21` narrowed the `48`-stud road deck inside `Road_Bridge`'s stone parapets (`±28`), and non-bridge `SpineIndex % 9 == 4` covered bridges did not guard against `HouseSlot`/`DecorHouse`/`HouseSide` driveways.
- **Summary of Changes (`ServerStorage.Modules.ChunkBuilder`):**
  - Added `getStraightRoadForward(cell)` deriving the exact road forward vector strictly from `cell.Mask` (`N + S` ↁE`(0, 0, -1)`, `E + W` ↁE`(1, 0, 0)`, returning `nil` on turns/intersections so landmarks never spawn across curves or junctions) and replaced both broken `ProceduralRoadGraph.DirVector(cell.Dir)` calls.
  - Widened `CoveredBridgeLandmark` posts and side walls from `±21` to `±27.5` (`BridgeRoof.Size.X = 58.0`) so they cleanly frame `Road_Bridge`'s outer stone parapets (`±28`) with `54` studs of clear two-lane highway, and guarded non-bridge covered bridges with `HouseSlot == nil and DecorHouse == nil and HouseSide == nil`.
  - Pushed `PoliceRoadblockLandmark` and `BurningWreckLandmark` shoulder offsets to `±28.5` (also checking `cell.HouseSide`) so they sit cleanly on the roadside shoulder without jutting across the main lane.
- **Studio Paths Modified:**
  - `ServerStorage.Modules.ChunkBuilder` (modified)
- **Verification:** Live Play-mode tested via `ChunkBuilder.BuildRoadChunk` + swept collision `Blockcast` (`22W ÁE11H` across the full `96`-stud length) on real East-West & North-South `Bridge`, East-West `PoliceRoadblock`, and East-West `BurningWreck` chunks: all 5 tests reported **`100% CLEAR 22W ÁE11H`** (`wallLook = (1, 0, 0)` on E-W, `(0, 0, -1)` on N-S, `distFromCenter = 27.5`), Play-mode `screen_capture` confirmed front-to-back lantern alignment down the open E-W bridge, and `get_console_output` showed **zero console errors**. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`ChunkBuilder`) in Team Create!

## 2026-11-22  ERiplatki (via Antigravity)  EFull Restart Van Respawn & Chaser Respawn Fix + Zero-Gore RipApart Finisher
- **Summary of Changes:** Fixed the full-restart flow (`VoteRestart` / `executeFullRestart` / `ShiftService:ResetEverythingToZero`), Chaser respawn after eating the van, and optimized Chaser Finisher 4 (`RipApart`) to eliminate lag and match the horizontal chest-height split animation without gore or blood (saved `"The game part"` placeId 93445054108906 at Version 310).
  1. **Full Restart & Van Respawn (`ShiftService`, `DeathService`, `TaxService`):**
     - Captured a pristine snapshot of `DeliveryVan`'s `BasePart` `Transparency`/`CanCollide` and `Light`/`Beam`/`ParticleEmitter`/`SurfaceGui`/`ProximityPrompt` `Enabled` states at startup (`captureVanPristineSnapshot`) and restored it in `ShiftService:ResetEverythingToZero()`.
     - Anchored `DeliveryVan.PrimaryPart` before map/chunk reset, reset all monsters (`MonsterService:ResetAll()`), pivoted `DeliveryVan` to `vanSpawnCF + Vector3.new(0, 2.2, 0)` (safe clearance above `Factory.Main_Floor_Slab`), zeroed all part velocities, and unanchored after `0.15s` so the van settles cleanly on its suspension at the depot instead of falling through the floor or staying invisible/non-collidable.
     - Made `TaxService:SettlePlayerRun(..., "Restart", ...)` flush `DataService` asynchronously (`task.spawn`) and wrapped settlement in `pcall` inside `DeathService.executeFullRestart()` so DataStore latency can never stall or abort a crew restart.
     - Fixed `DeathService.executeFullRestart()` `SpawnLocation` fallback lookup so respawned players always land cleanly on `SpawnLocation`.
  2. **Chaser Respawn Cleanup (`ChaseMonster`):**
     - Updated `ChaseMonster:Reset()` and `ChaseMonster:_beginChase()` to always clean up devour constraints (`DevourAlignPosition`, `DevourAlignOrientation`, `DevourGrabAttachment`), restore van collision/visibility (`_setVanSwallowedCollision(van, false)`), reset all hunt/finisher state, and unanchor/release any grabbed players (`_releaseVictimState`), ensuring `chasemonster spawn` works cleanly after a swallow or restart.
  3. **Zero-Lag, Zero-Gore Chaser Finisher 4 (`ChaseMonster`, `ChaseMonsterController`):**
     - Replaced the laggy 14-part crimson debris burst and 18-stud stretched R6 hip `Motor6D.C0` offset with a clean horizontal chest-height grab (`RipLift`, anchored victim facing front-on camera with subtle struggle shake) followed by a smooth outward two-half visual silhouette split (`ChaserCleanSplitFX`, anchored non-colliding upper/lower halves sliding outward `±7.5` studs and fading over `0.72s`) with zero blood, gore, or organs matching the user's reference video keyframes.
- **Studio Paths Modified/Created (`The game part`, placeId `93445054108906`):**
  - `ServerStorage.Modules.Monsters.ChaseMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (modified)
  - `ServerScriptService.Server.Services.ShiftService` (modified)
  - `ServerScriptService.Server.Services.DeathService` (modified)
  - `ServerScriptService.Server.Services.TaxService` (modified)
- **Verification (Play Solo, `"The game part"` v310):**
  - Triggered `chasemonster rip` -> confirmed `VanSwallowed = true`, `RipLift` -> `RipSplit` -> player death with zero lag and zero game-script errors.
  - Fired `ReviveRequest("VoteRestart")` -> confirmed `VanSwallowed = false`, `VanFuel = 100`, `DeliveryVan` restored within `0.75` studs of original depot spawn (`43,756` visible parts, `38` solid parts, `0` leftover devour constraints, `Anchored = false`), and player respawned `3.49` studs from `SpawnLocation`.
  - Triggered `chasemonster spawn` immediately after restart -> confirmed `ChaseActive = true`, `ChaseState = "Spawning"`.
- **New Dependencies:** None.


---

## 2026-11-22  Ejusthyne1205 (via Antigravity)  EStaged & Configured `CreepyCrawlie` Skinned Monster Asset
- **Summary of Changes:**
  - Renamed imported `Workspace.Scene` ↁE`CreepyCrawlie` (`PrimaryPart = CreepyCrawlie_Export_Mesh`, 19-bone skinned PBR `MeshPart` with `SurfaceAppearance` maps `ColorMap = rbxassetid://113635959479475`, `RoughnessMap = rbxassetid://130377133219500`, `MetalnessMap = rbxassetid://77600376324606`, `NormalMap = rbxassetid://127595576241712`), set `Anchored = true, CanCollide = false`, added `Animator` under `AnimationController`, and renamed `ServerStorage.RBX_ANIMSAVES.Scene` ↁE`CreepyCrawlie` (preserving `CreepyCrawlie_Move` `KeyframeSequence` and updating `AnimSaves.Value`).
  - Proportionally scaled via `Model:ScaleTo(4.0)` (`0.94 ÁE0.65 ÁE0.91` ↁE`3.76 ÁE2.62 ÁE3.65` studs, scaling mesh & all 19 bones cleanly), grounded flush at `botY = 0.00` facing `(0, 0, -1)` right beside `Monster4_Gremlin` in `Workspace.MonsterModels.CreepyCrawlie` (`(266.50, 1.31, -77.60)`), and saved a clean origin-centered template copy at `ReplicatedStorage.Assets.Monsters.CreepyCrawlie`.
- **Studio Paths Modified/Created:**
  - `Workspace.MonsterModels.CreepyCrawlie` (moved, renamed, scaled, grounded)
  - `ReplicatedStorage.Assets.Monsters.CreepyCrawlie` (created template copy)
  - `ServerStorage.RBX_ANIMSAVES.CreepyCrawlie` (renamed from `Scene`)
- **Verification:** Visual Studio `screen_capture` (`CreepyCrawlieLineup`) confirmed clean ground contact (`botY = 0.00`), forward facing matching the rest of the `MonsterModels` lineup, crisp PBR textures, and proportional scale next to `Monster4_Gremlin`, `Monster5_Cargo`, and `Rig`.

---

## 2026-11-22  ERiplatki (via Antigravity)  ESwallowed Van Void-Fall Fix, Warehouse Respawn Fix & Smooth Visible Finisher 4
- **Summary of Changes:** Diagnosed and fixed the three root causes behind the swallowed van vanishing after restart, players respawning at their road death location instead of the warehouse, and Chaser Finisher 4 (`RipApart`) killing instantly with a client lag spike (saved `"The game part"` placeId 93445054108906 at Version 316).
  1. **Swallowed Van Permanently Falling Into Void (`ChaseMonster`, `ShiftService`):**
     - Root cause: `ChaseMonster:_setVanSwallowedCollision(van, true)` set `CanCollide = false` on all 2,035 van parts without anchoring them, so gravity immediately dropped `DeliveryVan` straight through the floor past `FallenPartsDestroyHeight (-500)` and Roblox permanently deleted `DeliveryVan` (leaving restart unable to find it and `chasemonster spawn` returning `"DeliveryVan is not ready yet."`).
     - Fix: Anchored all `BasePart`s (and zeroed velocities) inside `_setVanSwallowedCollision(van, true)` before disabling collision, and cleanly unanchored all parts in a second pass after restoring collision on `_setVanSwallowedCollision(van, false)`. Removed `van:PivotTo(safeCF)` from `ChaseMonster:Reset()` so full restarts keep the van at the warehouse depot.
     - Added a pristine `ServerStorage.DeliveryVanBackup` safety clone in `ShiftService` and updated `ShiftService:ResetEverythingToZero()` to anchor during chunk teardown, restore pristine `Transparency`/`CanCollide`, pivot to `vanSpawnCF + Vector3.new(0, 2.2, 0)`, and cleanly unanchor all 2,035 van parts after `0.12s` (avoiding re-anchoring Edit-mode parts captured before `VanDrive` unanchors them).
  2. **Warehouse Respawn Fix on Restart & Post-Swallow Revive (`DeathService`):**
     - Root cause: `executeFullRestart()` ran `plr:LoadCharacter()` followed by `plr.Character or plr.CharacterAdded:Wait()`, which grabbed the old dead character model instead of waiting for the newly spawned character; additionally `mode == "Revive"` fell back to `st.LastDeathCF` when `VanSwallowed == true`, teleporting players back to their road death spot with no van.
     - Fix: Connected `plr.CharacterAdded:Once(...)` *before* calling `plr:LoadCharacter()` to guarantee the new character is teleported to `SpawnLocation` inside the warehouse with zeroed velocity. Updated `VoteRestart` to execute immediately for developers or when `VanSwallowed == true`, and routed `Revive` when `VanSwallowed == true` through `executeFullRestart()`.
  3. **Visible, Lag-Free, Zero-Gore Chaser Finisher 4 (`ChaseMonster`, `ChaseMonsterController`):**
     - Root causes: `ChaseMonster` called `killVictim` at `0.18s` into `RipSplit` (instantly opening the death screen before the animation played), `ChaseMonsterController` triggered `triggerSwallowBlackout(1.0, 0.65)` on `RipSplit` (blinding the victim), and `setVanHiddenForSwallow()` iterated `vv:GetDescendants()` across **84,630 cloned world parts** inside `CabInterior.CamMonitor`'s `ViewportFrame`, freezing the client for ~0.91s whenever the van was swallowed.
     - Fix: Extended `RipLift` to `0.85s` and `RipSplit` to `1.20s` with `killVictim` delayed until `0.95s` into `RipSplit`; removed `triggerSwallowBlackout` and part-cloning FX in favor of clean `Motor6D.C0` limb separation offsets; slowed arm pull IK (`0.55s`) for readability; updated `setVanHiddenForSwallow` to skip `ViewportFrame`/`SurfaceGui`/`BillboardGui`/`ScreenGui` subtrees so only the ~2,035 real van parts are touched.
- **Studio Paths Modified (`The game part`, placeId `93445054108906`):**
  - `ServerStorage.Modules.Monsters.ChaseMonster` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController` (modified)
  - `ServerScriptService.Server.Services.ShiftService` (modified)
  - `ServerScriptService.Server.Services.DeathService` (modified)
- **Verification (Play Solo, `"The game part"` v316):**
  - Moved player onto the road `(0, 6, 80)` and triggered `chasemonster rip`: confirmed `RipLift` (`t=0.00s`, `hp=125`) -> `RipSplit` (`t=0.49s`, `hp=125`) -> kill at end of split (`t=1.42s`, `hp=0`), `ripSplitMaxDt=0.0683s`, zero blackout, and `DeliveryVan` stayed alive (`vanExists=true`).
  - Fired `ReviveRequest("VoteRestart")`: confirmed player respawned inside warehouse at `(-40.1, 4.9, 301.4)` (`HP=125`, `Dead=false`), `DeliveryVan` restored at depot `(-57.2, 1.9, 340.2)` with `VanSwallowed=false`, `VanFuel=100`, `LocHid=0`, and server `Anch=0, Unanch=2035, Invis=49` (identical to startup).
  - Triggered `chasemonster spawn` immediately after restart: confirmed `ChaseActive=true`, `ChaseState=Spawning`.
- **New Dependencies:** None (`ServerStorage.DeliveryVanBackup` runtime backup clone).

---

## 2026-11-22  Ejusthyne1205 (via Antigravity)  E`CreepyCrawlieController`: Eerie Face Tracking, Sideways Head Tilt & Proximity Jaw Reaction
- **Summary of Changes:**
  - Created `StarterPlayer.StarterPlayerScripts.Client.Controllers.CreepyCrawlieController` (`--!strict`, `Loader`-managed, registered in `ControllerList`) driven automatically by `CollectionService` tag `"CreepyCrawlie"` (plus `Workspace.DescendantAdded` fallback for cloned templates).
  - Drives additive conjugated bone rotations on `Neck` (`35%` yaw/pitch, `18%` roll) and `Head` (`65%` yaw/pitch, `82%` roll) relative to `Body.TransformedWorldCFrame`'s canonical forward/up/right basis so every CreepyCrawlie tracks the nearest living player's `Head` within `55` studs (`±120°` yaw, `-38°..+68°` pitch) with an eerie drifting sideways head-cock (`~22°`)  Eworking cleanly at any world rotation/climb angle and layering smoothly on top of `CreepyCrawlie_Move` without breaking animations.
  - Drives proximity `Jaw` opening (`0° ↁE-30°` from `26` down to `5.5` studs) with periodic nervous micro-twitch bursts as players step close.
  - Supports optional `LookTarget` (`Vector3`) and `LookDisabled` (`boolean`) model attributes for future scripted encounters.
  - Tagged both `Workspace.MonsterModels.CreepyCrawlie` and `ReplicatedStorage.Assets.Monsters.CreepyCrawlie` with `"CreepyCrawlie"` so all future cloned instances inherit face tracking and jaw reactions automatically.
- **Studio Paths Modified/Created:**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.CreepyCrawlieController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
  - `Workspace.MonsterModels.CreepyCrawlie` & `ReplicatedStorage.Assets.Monsters.CreepyCrawlie` (tagged `"CreepyCrawlie"`)
- **New Dependencies:**
  - `CollectionService` tag: `"CreepyCrawlie"`.
  - Optional model attributes: `LookTarget` (`Vector3`), `LookDisabled` (`boolean`).
- **Verification:** Live Play-mode verified on a runtime-cloned `ReplicatedStorage.Assets.Monsters.CreepyCrawlie` angled `45°` off-axis at `10.1` studs from the player: confirmed automatic controller registration, `Exact faceDot = 0.9864` aimed straight at `LocalPlayer.Character.Head`, eerie sideways head tilt (`roll = -18.5°`), proximity jaw unhinge (`jawX = -21.2°`), clean bone reset on `LookDisabled = true` (`0.00°`), Play-mode `screen_capture` visually confirming the twisted head stare & open toothed jaw, and **zero console errors**. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`CreepyCrawlieController`, `ControllerList`) in Team Create!


### Follow-up same date  E`justhyne1205 (via Antigravity)`  E`CreepyCrawlie` Streaming Fix & Factory Floor Placement
- **Root Cause Found:** With `Workspace.StreamingEnabled = true`, moving or streaming a `CreepyCrawlie` model without `Atomic` streaming could deliver `CreepyCrawlie_Export_Mesh` or its `Bone` hierarchy after `CollectionService:GetTagged("CreepyCrawlie")` / `GetInstanceAddedSignal` fired, causing initial `buildEntry()` lookup to return `nil`.
- **Summary of Changes:**
  - Updated `StarterPlayer.StarterPlayerScripts.Client.Controllers.CreepyCrawlieController`: added `tryRegisterFromDescendant()` (registering on `CreepyCrawlie_Export_Mesh` `MeshPart` or `Head` `Bone` streaming in under a `CreepyCrawlie` ancestor) plus a lightweight `1.0s` periodic sweep over `CollectionService:GetTagged("CreepyCrawlie")` so late-streamed or reparented instances always bind cleanly.
  - Set `ModelStreamingMode = Enum.ModelStreamingMode.Atomic` on `Workspace.MonsterModels.CreepyCrawlie` and `ReplicatedStorage.Assets.Monsters.CreepyCrawlie` (removed temporary `Workspace.StartArea.CreepyCrawlie` test clone after Play-mode verification).
- **Verification:** Live Play-mode tested directly on `Workspace.StartArea.CreepyCrawlie` (no manual test spawns): `Spawn_StraightOn` (`dist = 10.0`, `faceDot = 0.9978`, `roll = 24.2°`, `jawX = -21.4°`) -> moved to `Moved_Right_Flank` (`dist = 9.8`, `faceDot = 0.9901`, `roll = 25.1°`, `jawX = -21.4°`), with zero `CreepyCrawlieController` errors. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`CreepyCrawlieController`, `ControllerList`) in Team Create!

---

## 2026-11-22  ERiplatki (via Antigravity)  E4-Phase Front-Page Release Polish (29 Features)
- **Summary of Changes:** Implemented and verified all 29 front-page release polish features across 4 batched phases in `"The game part"` (`placeId 93445054108906`, saved at Versions `324`, `326`, `328`, and `330`):
  - **Phase 1  EPackage Overhaul, Wrist Scanner & Cargo Manifest (`PackageService`, `ChuteService`, `ShiftService`, `SprintService`, `CarryAnimController`, `ShiftController`):**
    1. Printed top/front shipping labels (`SurfaceGui`) with `#HOUSE ADDRESS`, parcel class, and barcode stripes; strict address validation on delivery (rejects mismatched parcels with red terminal error & abrasive buzzer).
    2. Four distinct parcel shapes & materials: `StandardBox`, `HeavyCrate` (-15% walk speed via `CarryWeightMult`), `LongTube`, and crinkly `PlasticMailer` with custom handling audio.
    3. Active Wrist-PDA Barcode Scanner delivery (`HoldDuration = 0.45s` on `DeliverPrompt` or `[LMB]` on porch pad) with left/right wrist-aim pose in `CarryAnimController` and live sweeping neon amber laser beam.
    4. `[LMB]` Package Lob/Throw mechanic with material bounce audio and hard-impact integrity damage (`Condition` `25..100`).
    5. Borderless, text-only top-right streaming terminal porch drop receipt (`GRADE: S`, speed bonus, cargo integrity).
    6. Bottom-right Package Condition Wireframe HUD (with fracture lines below 90%) + in-world amber laser porch silhouette (`[ SCAN ZONE: #ADDRESS ]`).
    7. `[Tab]` Van Cargo Manifest Checklist overlay inside `DeliveryVan` with green `[✓]` checkmarks and strikethroughs.
  - **Phase 2  EPlayer Locomotion, Co-Op Juice & Industrial Hotbar (`NetDefs`, `ShiftService`, `FlashlightService`, `FlashlightController`, `VanDrive`, `SprintController`, `HotbarController`, `ControllerList`):**
    8. `DeliveryVan` teammate bumper bump (> 8 mph): non-lethal comedic `-5 HP` knockback, 1.2s ragdoll tumble, squeaky shoe slide SFX, double-beep auto-honk, and bobblehead/dice rattle.
    9. `[Space]` Low Obstacle Vaulting over waist-high guardrails/porch rails maintaining sprint momentum.
    10. `[T]` Shoulder-Mounted Flashlight Clip (`FlashlightShoulderClip` + `ShoulderFlashlightBracket` on chest/torso, hands free while carrying).
    11. True First-Person Body Awareness (torso/arms/legs/boots visible when zoomed in + turn/stop camera inertia sway).
    12. Surface-specific dynamic footsteps (wet asphalt, wood porch, metal van floor, grass/mud) + dark radial panic vignette, panting, and boosted heartbeat when stamina < 15% or monster <= 35 studs.
    13. Hold `[C]` Quick Retro Walkie Callout Wheel (4 wedges + radio-filtered squelch SFX & crew subtitles).
    14. Docked Industrial Amber Hotbar (`HotbarController`, Slots 1 E: Flashlight, Active Package, Emergency Jerrycan `+35%` fuel, Wrist PDA).
    15. Circular Segmented Stamina Arc around Center Crosshair with clean 1-line revert flag (`local USE_CIRCULAR_RETICLE_STAMINA = true` in `SprintController`).
  - **Phase 3  EVan Cab & Driving Immersion (`ShiftService`, `VanAudioController`, `VanImmersionController`, `ControllerList`):**
    16. Moving Van Cargo Hop-In (`[E]` behind open moving rear bumper hauls runner inside cargo bay).
    17. `[P]` Dual Articulated Windshield Wipers + squeak SFX + 1st-person windshield mud splatter overlay.
    18. Live Rearview Mirror threat readout glass + 2nd-order Spring-Physics hanging Fuzzy Dice.
    19. Clickable spring-loaded Passenger Dashboard Glove Box with 2-slot stash UI.
    20. Handbrake (`[Space]`/`[B]`) pooled dark rubber skid marks, rear tire smoke emitters, and asphalt squeal audio.
    21. In-Cab Acoustic Muffling (`EqualizerSoundEffect` low-pass on storm/rain when cab is sealed) + metallic tin-roof rain patter.
    22. Collectible Porch Cassette Tapes + unlockable tape radio channel + EBS monster warning alerts + 3-second rotating-reel Cassette Tape HUD with VU needle.
  - **Phase 4  EWarehouse Depot Life, Revive Cinematic & Threat Interference (`ChuteService`, `ShiftService`, `DeathService`, `WristMenuController`, `DeathScreenController`, `VanImmersionController`):**
    23. Wired up existing `StartArea.PersonalUpgradeStation.Stamina_Vending_Unit_Node` (`$15` Team Cash -> coin drop, physical soda can drop, 30s Infinite Sprint buff).
    24. Integrated `PdaStartShiftBtn` (`>>> START SHIFT #X (PUNCH IN) <<<`) directly onto the first PDA screen (`Page_Status` in `WristMenuController`).
    25. Chute Jam & `[E] KICK CHUTE` unjam mechanic with hollow iron clang & 2-box burst.
    26. `StartArea.MonsterEncounterCorkboard` with 12 clean Polaroid encounter frames (zero scribbled warnings) unlocking dynamically as monsters are encountered.
    27. `StartArea.DepotPASpeaker` playing muffled crackling 1980s lounge jazz + 60Hz fluorescent hum + periodic ballast flicker & `DepotPowerTransformer` storm sparks.
    28. Full Terminal Revive Decompile Sequence (`DeathScreenController.playReviveDecompileSequence`): CRT vertical collapse -> moving scanline void -> exponential hyper-FOV dolly zoom (`70° -> 115°`) -> RGB chromatic glitch sweep -> inside-to-corner tile dissolve + RGB body reconstruction + defib crack & gasp.
    29. Dynamic Monster Threat Interference on HUD (<= 40 studs: VHS tracking tears, RGB edge chromatic bars, and speedometer odometer jitter).
- **Studio Paths Modified/Created (`The game part`, placeId `93445054108906`):**
  - `ReplicatedStorage.Shared.NetDefs` (modified)
  - `ServerScriptService.Server.Services.PackageService` (modified)
  - `ServerScriptService.Server.Services.ChuteService` (modified)
  - `ServerScriptService.Server.Services.ShiftService` (modified)
  - `ServerScriptService.Server.Services.SprintService` (modified)
  - `ServerScriptService.Server.Services.FlashlightService` (modified)
  - `ServerScriptService.Server.Services.DeathService` (modified)
  - `Workspace.DeliveryVan.VanDrive` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.CarryAnimController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.FlashlightController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.SprintController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.HotbarController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAudioController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanImmersionController` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.DeathScreenController` (modified)
- **Verification (Play Solo across all 4 phases, final v330):**
  - Verified all 4 phases in Play Solo with **zero game script errors** and **zero failed asset loads** (swapped invalid `9114221895` to verified `9112857056`; fixed `FlashlightController` `aimPitchSmooth` scope reference).
  - Confirmed multi-shape labeled boxes, `PorchScanSilhouette`, `HoldDuration = 0.45s` wrist scan, `IndustrialHotbarGui`, `StaminaReticleArc`, `ShoulderFlashlightBracket`, `WalkieCalloutFX`, `ClientVanImmersionFX` (wipers/dice/glovebox/smoke/rearview glass), `PorchCassetteTape`, `DepotVendingPrompt` (29.7s sprint buff), `MonsterEncounterCorkboard` (12 polaroids), `DepotPASpeaker` (jazz + 60Hz hum), `PdaStartShiftBtn`, and `ReviveCinematicGui` (`PeakFOV = 101.9° -> EndFOV = 70.0°`, clean teardown).
- **New Dependencies:**
  - `NetDefs` remotes: `WalkieCallout` (C2S), `WalkieCalloutFX` (S2C), `PlayerAction` (C2S), `PlayerActionFX` (S2C).


### Follow-up same date  E`Riplatki (via Antigravity)`  E16-Item QA Polish Pass
- **Summary of Changes (`"The game part"`, `placeId 93445054108906`, saved at Version `332`):**
  1. **WristMenu Layout Fix (`WristMenuController`):** Expanded `BottomRightDock` (`472x486`) and tightened `Page_Status` vertical layout (`statsBox` `Y=94, H=136`, `PdaStartShiftBtn` `Y=236, H=32`, `StatusVanBox` `Y=274` with `ClipsDescendants = true` & `TextWrapped = true`) so van hull/upgrades/contracts text never overflows or clips off-screen.
  2. **Chaser ~2-Min Spawn Timing (`ChaseMonster`):** Raised `StillWarnSeconds` (`95s`), `StillTriggerSeconds` (`120s`), `StopDelayWarnSeconds` (`100s`), `StopDelayTriggerSeconds` (`120s`), and `PostChaseCooldown` (`45s`).
  3. **Denser Revive Glitch Animation (`DeathScreenController`):** Upgraded Stage 3 RGB glitch sweep to 36 varied pixel-block clusters and Stage 4 inside-to-corner dissolve to a crisp `20ÁE2` (`240` pixel cubes) mosaic.
  4. **Revive After Chaser Preserves Run (`DeathService`, `ChaseMonster`, `MonsterService`):** Removed `executeFullRestart()` from `mode == "Revive"` when `VanSwallowed == true`; instead calls `MonsterService:ClearChaseMonster()` which restores `DeliveryVan` cleanly at `_devourRoadSafeCF` on the road without wiping shift/cash, while `MonsterService:ResetAll()` passes `skipRoadPivot = true` for full restarts.
  5. **True First-Person Head/Body Offset & Co-Op Lean (`SprintController`):** Moved 1st-person `CameraOffset` forward (`Z = -0.82, Y = 0.14`) so looking down shows your legs/boots, and replicated camera pitch (`FlashlightAim`, throttled `0.16s` when flashlight is off) to tilt all players' R6 `Torso.Neck.C0` forward/down so teammates see you look down.
  6. **Drop-First Wrist-Scan Delivery (`ShiftService`, `PackageService`, `ShiftController`, `CarryAnimController`):** `DeliverPrompt` and `[LMB]` porch scan now require dropping the parcel onto the porch pad first (`[G]`), then scanning the dropped box (`FindDroppedBoxNear` + `ConsumeDroppedBox` + laser sweep + Wrist-PDA aim pose even with empty hands).
  7. **Fresh-Server Party Restart + Studio Fogwall Reset (`DeathService`, `ShiftService`):** In live servers, `VoteRestart` reserves a fresh private server (`TeleportService:ReserveServer` + `TeleportToPrivateServer`) to rejoin the whole party into a new empty server; in Studio fallback, `ShiftService:ResetEverythingToZero()` pivots `DeliveryVan` back to the depot *before* `MapService:ResetForShift()` and explicitly destroys `BackFogBarrier` + resets `Lighting` fog.
  8. **Rare Chute Jams & Sliding Kick Prompt (`ChuteService`):** Raised jam threshold to `>= 14` boxes with a `25%` chance once per restock, and mounted `KickChutePrompt` onto a sliding `ChuteKickPromptAnchor` that tracks the nearest player along the accessible side of `DeliveryChute`.
  9. **Audible Surface Footsteps (`SprintController`):** Replaced silent plastic loop with a stride-distance accumulator (`4.6` / `5.8` studs + raycast material fallback) playing EQ-shaped wood, metal, mud/grass, and wet asphalt steps.
  10. **Removed Windshield Dirt Overlay (`VanImmersionController`):** Removed `WindshieldMudOverlay` and `mudFlecks` while keeping `[P]` 3D articulated wipers & squeak SFX.
  11. **Stronger Van Bumper Bump & Hitbox (`VanDrive`, `VanImmersionController`):** Lowered trigger speed to `8.0` studs/s, expanded hitbox to cover `FrontBumper` (`localZ = -16.8..15.2`), boosted launch velocity (`52` push + `28` up), and relayed `VanBumpLaunch` to the hit client so physics ownership applies the launch reliably.
  12. **Strict Chat-Focus Input Guard (`VanController`, `PromptUIController`, `ShiftController`, `SprintController`):** Disabled `ProximityPromptService.Enabled` and hid custom prompt GUIs on `TextBoxFocused`, and added `UserInputService:GetFocusedTextBox() ~= nil` guards across van/foot keybinds.
  13. **Built-In Glove Box & Cab-Only Visibility (`VanImmersionController`):** Removed synthetic `ClientGloveBoxLid`, attached `GloveBoxPrompt` directly to `DeliveryVan.CabDetail.Dash.GloveboxPanel` (`RequiresLineOfSight = true`, `MaxActivationDistance = 6`), and gated `Enabled = seated and noTextbox`.
  14. **Reverted Circular Stamina Bar (`SprintController`):** Set `USE_CIRCULAR_RETICLE_STAMINA = false` to restore the classic linear stamina bar.
  15. **Rarer Porch Cassette Tapes (`ShiftService`):** Reduced `PorchCassetteTape` spawn rate to ~18% per stop.
- **Verification (Play Solo, `"The game part"` v330–v332):** Confirmed `StatusVanBox` fits cleanly inside `Body`, `StaminaReticleArc.Visible = false`, `WindshieldMudOverlay` & `ClientGloveBoxLid` removed, `GloveBoxPrompt` attached to built-in `GloveboxPanel` and disabled outside van, `ChuteKickPromptAnchor` present, `Revive` after Chaser preserved `$250` cash & restored `VanSwallowed = false` with `ReviveCinematicGui`, and `VoteRestart` cleared `BackFogBarrier`.

## Follow-up Fixes: Head Tilt/Yaw, Mouse Flashlight Aim, 1st-Person Body, Denser Glitch & Vault Removal (Riplatki)
- **Head Tilt & Left/Right Yaw + Mouse Flashlight Aim (`SprintController`, `FlashlightController`, `FlashlightService`):** Removed the detached `Z = -0.20` neck offset, fixed `Torso.Neck.C0` rotation sign, clamped pitch (`[-0.45, 0.45]`) and added left/right yaw (`[-0.55, 0.55]`) tracking, and updated flashlight aiming to raycast toward the mouse cursor (`ViewportPointToRay`) with replicated `FlashlightAimYaw`.
- **1st-Person Body Visibility (`SprintController`):** Bound `FPBodyVisibility` at `Enum.RenderPriority.Camera.Value + 5` so `LocalTransparencyModifier = 0` persists after Roblox's `TransparencyController` when zoomed all the way in.
- **Denser Revive Glitch Pixels (`DeathScreenController`):** Ramped `playReviveDecompileSequence()` RGB glitch cubes quadratically from `8` to `96` over `0.60s`.
- **Vaulting Removed (`SprintController`):** Completely removed `tryLowObstacleVault()` and its `Space` input binding.
- **Verified:** Play Solo `Client` check confirmed `torsoLTM = 0`, `legLTM = 0`, `neckPos = (0, 1, 0)`, `pitchAttr = -0.29`, `yawAttr = 0.26`, `opticsMouseDot = 0.9998`, `vaultAttr = nil`, zero game script errors; saved to Team Create version 333.

## Remove Head Look Movement (Riplatki)
- **Removed Head Look Tilt/Yaw (`SprintController`, `StarterGui.Realism Mod.Realistic Head Movement`):** Removed the on-foot `Torso.Neck.C0` pitch/yaw loop from `SprintController` and disabled `StarterGui.Realism Mod.Realistic Head Movement` (`Disabled = true`), keeping 1st-person body visibility (`FPBodyVisibility`), mouse flashlight aim, denser revive glitch pixels, and vault removal intact.
- **Verified:** Play Solo `Client` check confirmed `neckUnchanged = true`, `torsoLTM = 0`, `legLTM = 0`, `opticsMouseDot = 0.9798`, zero game script errors.

## CreepyCrawlie Swarm Monster, Procedural Wall-Crawling & Stomp/Vengeance (Riplatki)
- **Server AI (`ServerStorage.Modules.Monsters.CreepyCrawlieMonster` + `MonsterService`):**
  - Day 2+ outside-only spawner starting with 1 scout and escalating over shift time & days up to an 8-crawler swarm (never enters depot or sealed van).
  - 3D multi-raycast surface-normal crawling across floors, walls, and roofs with ceiling/eave drop-pounce ambushes.
  - Adaptive learning AI: tracks flashlight exposure to flank outside beam cones and records high-traffic player hotspots.
  - Flashlight counterplay scatters lone scouts, while swarms (`3+`) and enraged crawlers resist.
  - Instant pack finishers (`PullApart` with 2+ crawlers, `LegsUpDevour` with 3+ crawlers) plus solo ankle-bites (`-12 HP`), all wired to `DeathService` & `BestiaryDefs`.
  - Stomp-to-kill (`[E]` or jump-landing on a crawler) instantly kills it, triggers a hive vengeance shriek (all survivors enrage and relentlessly hunt the killer), and spawns `+2` extra enraged crawlers.
- **Client Procedural Animation & FX (`CreepyCrawlieController`, `NetDefs`):**
  - Added procedural 5-leg `Bone.Transform` gait & body scuttle across `Leg_FL`, `Leg_FR`, `Leg_ML`, `Leg_MR`, and `Leg_Rear` layered with existing `Neck / Head / Jaw` tracking.
  - Wired `[E]` stomp input (`CrawlieStomp`) and `CrawlieFX` squish/shriek/finisher audio & alerts.
- **Verified:** Play Solo `Server` & `Client` tests confirmed scout spawn, `IsDead` on stomp + 2 enraged reinforcement spawns, `legMoved = true`, `bodyMoved = true`, zero game script errors; saved to Team Create version 338.

## Remove Custom Footsteps & Add CreepyCrawlie Admin Panel / Cmdr / Death Metadata (Riplatki)
- **Removed Custom Footsteps (`SprintController`):** Removed `playSurfaceStep`, `stepRayParams`, `strideAccum`, and the stride-distance footstep loop so default Roblox footsteps are restored without water-splash audio.
- **Admin Panel & Cmdr (`WristMenuController`, `ServerScriptService.Cmdr.Commands.creepycrawlie`, `creepycrawlieServer`):** Added `creepycrawlie` command (`spawn | swarm | clear`, aliases `cc`, `crawlie`, `swarm`) and the **Creepy Crawlie** section in the Wrist PDA Admin tab.
- **Death Screen (`DeathService`):** Added `CreepyCrawlie` entry to `THREAT_META`.
- **Verified:** `loadstring` syntax checks passed on all 5 scripts and saved to Team Create version 342.

## Fix CreepyCrawlie Movement, Stomp Prompt & Van Roadkill (Riplatki)
- **Active Movement for Admin/Cmdr-Spawned Crawlers (`CreepyCrawlieMonster`):** Added `Forced = true` for Admin/Cmdr-spawned crawlers so `Update` ticks them even in Prep/Depot/Day 1 while keeping natural Day 2+ outside spawning gated.
- **Visible `[E] Stomp` Prompt (`CreepyCrawlieMonster`):** Added a `ProximityPrompt` (`StompPrompt`, `ActionText = "Stomp"`, `ObjectText = "Creepy Crawlie"`, `MaxActivationDistance = 8.0`) directly on each crawler's `MeshPart`, wired to `_killCrawler`.
- **Van Roadkill (`CreepyCrawlieMonster`):** Added `DeliveryVan` overlap check (`speed >= 8` studs/s within van footprint) to squish & kill crawlers when run over.
- **Verified:** Play Solo `Server` test confirmed `hasPrompt = true` and `movedDist = 7.25` studs in Prep/Depot; saved to Team Create version 343.

## Fix CreepyCrawlie Orientation, Level Caps, Delayed Backup, Slow Rip-Apart & Stomp Sound (Riplatki)
- **Fixed Sideways Walking (`CreepyCrawlieMonster`):** Verified `MeshPart` local axes (`Head = -Z`, `Up = +Y`) and updated `buildCrawlieCFrame` to `CFrame.lookAt(p, p + fwd, n)` (`fwdDot = 1.0`, `upDot = 1.0`).
- **Level Caps & Delayed Backup (`CreepyCrawlieMonster`):** Added `getMaxSwarmForShift` caps (Day 2: `3`, Day 3: `5`, Day 4: `8`, Day 5+: `10+`) and delayed vengeance backup spawns by `3 Es` instead of instant spawns.
- **Slow Active Swarm Finisher & Attack Anims (`CreepyCrawlieMonster`, `CreepyCrawlieController`):** `PullApart` (`3.8s`) and `LegsUpDevour` (`4.2s`) now knock the player over (`PlatformStand = true` + topple impulse), swarm & tear over time with progressive HP ticks, animate rapid front-leg clawing/lunging (`IsAttacking`), and orbit a ground-level third-person camera around the downed player.
- **Replaced Stomp Sound (`CreepyCrawlieController`):** Removed `impact_water.mp3` completely and replaced `"Squish"` with a heavy low-passed `action_jump_land.mp3` thud (`PlaybackSpeed = 0.62`).
- **Verified:** Play Solo confirmed `fwdDot = 1`, `upDot = 1`, zero game script errors; saved to Team Create version 345.

## CreepyCrawlie Fight-Back Mash, Face-Up Knockdown & Opposite-Side Limb Ripping (Riplatki)
- **Face-Up Knockdown (`CreepyCrawlieMonster`):** Changed knockdown tilt to `CFrame.Angles(math.rad(82), 0, math.rad(6))` so knocked-down players lie on their back facing up (`LookVector.Y = 0.99`).
- **Random Opposite-Side Limb Ripping (`CreepyCrawlieMonster`, `CreepyCrawlieController`):** Randomly assigns 1 Left-side limb (`Left Shoulder` / `Left Hip`) and 1 Right-side limb (`Right Shoulder` / `Right Hip`) across grabbing crawlers (never same side). As crawlers slowly back up (`pullDist` 2.0 -> 4.8 studs), `stepGrabbedLimbs` rotates and stretches the grabbed R6 `Motor6D.Transform`s toward each monster.
- **Fight-Back Struggle (`NetDefs`, `MonsterService`, `CreepyCrawlieMonster`, `CreepyCrawlieController`):** Added `CrawlieMash` remote and `SWARM GRAB // MASH [E] TO BREAK FREE` struggle bar; mashing `[E]` / `[ButtonX]` pushes back `RipProgress` and breaks free (`PlatformStand = false`, scatters crawlers) when `BreakProgress >= 1`.
- **Verified:** Play Solo `Server` test confirmed `faceUpY = 0.9903`, `oppositeSides = true`, `brokeFree = true`, zero game script errors; saved to Team Create version 347.

## CreepyCrawlie 3-Hit QTE Fight-Back & Exact Limb Aiming (Riplatki)
- **3-Hit Key QTE (`CreepyCrawlieMonster`, `CreepyCrawlieController`, `MonsterService`):** Replaced `[E]` mash (which was intercepted by `StompPrompt`) with a 3-hit random key QTE (`Q`, `R`, `Z`, `X`, `Space`) with `QTEUpdate` prompts, wrong-key penalty, and `StompPrompt.Enabled = false` during grabs.
- **Exact Limb Aiming & Stretch (`CreepyCrawlieController`):** Replaced Euler approximation in `stepGrabbedLimbs` with `fromToRotation(-restWorld.UpVector, wantDir)` in `motor.C0` space so grabbed R6 limbs rotate directly toward the backing-up crawler and stretch outward as `RipProgress` increases.
- **Verified:** Play Solo `Server` & `Client` tests confirmed `promptDisabled = true`, `brokeFree = true`, `moved = true`, `tfPos = 0.35`, `resetClean = true`, zero game script errors; saved to Team Create version 347.

## Fix Motor6D.C0 Limb Rip Aiming & ProximityPrompt-Style QTE UI (Riplatki)
- **Fixed Limb Aiming (`CreepyCrawlieController`):** Switched `stepGrabbedLimbs` from `Motor6D.Transform` (which Roblox `Animator` overwrote every frame) to `Motor6D.C0` (saving/restoring `defaultMotorC0`), verified in live Play Solo `PullApart` (`aimDot = 0.999` on `Left Shoulder`, `0.997` on `Right Hip`, `c0Pos` stretching outward to `±1.41`).
- **ProximityPrompt-Style QTE UI (`CreepyCrawlieController`):** Replaced the rectangular struggle bar with the exact `PromptUIController` circular prompt (`54x54` dark circle, `GothamBold` keycap, dual-arc 360° golden progress ring, and `"Break Free (0/3)"` pill).
- **Saved:** Team Create version 348.

---

## 2026-11-23  EAntigravity (16-Bit Dithered CRT Pixel UI Design, 43-Asset Kit & 8 Lobby ScreenGuis)
- **Summary of Changes:**
  - Conducted a full UI design walkthrough and locked in the **16-bit Dithered CRT Terminal** visual system (`Arcade` + `Code` font pairing, Obsidian/Amber/Phosphor-Green/Crimson palette, notched hardware 9-slice frames, stepped pixel pips, dither headers, and scanlines).
  - Generated **43 crisp RGBA pixel-art PNG assets** (`Assets/UI/PixelCRT/`): 11 9-slice frames/buttons/tags (`Frame_Modal_Amber/Green/Crimson`, `Frame_Card_Dark/Green/Locked`, `Btn_Primary_Amber`, `Btn_Secondary_Dark`, `Btn_Danger_Crimson`, `Btn_Success_Green`, `Badge_Tag`), 6 tileable CRT/dither textures (`Tile_DitherHeader_Amber/Green`, `Tile_HazardStripe_Amber/Crimson`, `Tile_CRTScanlines`, `Tile_DitherStatic`), 4 gauge pips (`Pip_Amber/Green/Crimson/Empty`), `Divider_Pixel`, and 21 hand-crafted 16ÁE6 pixel icons, plus `_PreviewSheet.png` and `manifest.json`.
  - Uploaded all 43 PNGs via `Roblox_Studio.upload_image` and created **`ReplicatedStorage.Assets.PixelUI`** (`AssetCatalog` ModuleScript with `Colors`, `Fonts`, `Slices`, `Images`, `ApplyAssets`, and `ClearFallbacks`, plus 17 copy-pasteable Studio `Prefabs`) inside **`THE horror driving game`** (`placeId: 124598324996118`).
  - Built all **8 Lobby Pixel `ScreenGui` templates** in **`THE horror driving game` -> `StarterGui`** without modifying any existing controller Lua code (ready to wire up later):
    - `StarterGui.PixelLobby_TopBar` (`Enabled = true`)
    - `StarterGui.PixelLobby_Garage` (`Enabled = true` showcase default)
    - `StarterGui.PixelLobby_Items` (`Enabled = false`)
    - `StarterGui.PixelLobby_Emotes` (`Enabled = false`)
    - `StarterGui.PixelLobby_Dossier` (`Enabled = false`)
    - `StarterGui.PixelLobby_BayHUD` (`Enabled = false`)
    - `StarterGui.PixelLobby_Settlement` (`Enabled = false`)
    - `StarterGui.PixelLobby_Notification` (`Enabled = false`)
  - Verified all screens visually via Edit-mode `screen_capture`: caught and fixed `UIListLayout` default alphabetical sorting (`SortOrder = LayoutOrder`), `TopBar`-to-modal vertical clearance, `CanvasGroup` outer stroke clipping on `PixelLobby_Notification`, and added clean behind-image fallback styling (`HasFallbackBg` + `FallbackStroke` + `CloseBtn.FallbackLabel`) so the templates look crisp immediately while uploaded images await experience access sharing.
- **Studio Paths Modified/Created (`THE horror driving game`, `placeId: 124598324996118`):**
  - `ReplicatedStorage.Assets.PixelUI` (`AssetCatalog`, `Prefabs` ÁE17)
  - `StarterGui.PixelLobby_TopBar`, `PixelLobby_Garage`, `PixelLobby_Items`, `PixelLobby_Emotes`, `PixelLobby_Dossier`, `PixelLobby_BayHUD`, `PixelLobby_Settlement`, `PixelLobby_Notification`
- **Repository Files Added/Modified:**
  - `Assets/UI/PixelCRT/*` (43 PNGs + `_PreviewSheet.png` + `manifest.json`)
  - `GAME_DESIGN.md`, `LESSONS.md`, `DEVLOG.md`
- **New Dependencies:**
  - Instance attributes on PixelUI elements: `PixelAsset` (string asset key), `HasFallbackBg` (boolean for `AssetCatalog.ClearFallbacks`).
- **Next Steps / Known Issues:**
  - **Image Permission Step Needed in Studio:** The 43 uploaded PNGs belong to `MillionPlayzGamesAlt` and log `The experience doesn't have access permission to use asset id ...` until shared with `THE horror driving game` (either click **Share access** in Studio / Creator Hub for those assets, or bulk-import `Assets/UI/PixelCRT/*.png` into the Group via Studio Asset Manager and update `AssetCatalog.Images`). Once authorized, run `require(game.ReplicatedStorage.Assets.PixelUI.AssetCatalog).ApplyAssets(game.StarterGui, true)` in the Studio Command Bar to strip the temporary fallback strokes/fills and display the full 9-slice pixel art.
  - Existing Lobby controllers (`HubLobbyController`, `CurrencyController`, `NotificationController`) were deliberately left untouched; next step is wiring them to `StarterGui.PixelLobby_*` (or generating HUD/PDA pixel UIs next).
  - Remember to **Save / Publish `THE horror driving game`** and **Commit Drafts** (`AssetCatalog`) in Team Create.

### Follow-up same date  E`Antigravity`  EFixed `AssetCatalog` Edit-VM Cache & Tested Group Open Cloud Upload
- **Findings (`THE horror driving game`, `placeId: 124598324996118`):**
  - Diagnosed why `require(ReplicatedStorage.Assets.PixelUI.AssetCatalog).ApplyAssets(game.StarterGui, true)` did nothing in Studio's Command Bar: Studio's Edit VM cached the initial `require(AssetCatalog)` table before `ClearFallbacks` was added (`hasClearInSource = true`, `hasClearInRequire = false`).
  - Replaced `ReplicatedStorage.Assets.PixelUI.AssetCatalog` with a fresh `ModuleScript` instance and verified `hasClearInRequire = true`, `hasApplyInRequire = true`.
  - Refreshed `.Image` references (`195` GUI elements) and ran `ContentProvider:PreloadAsync`: all `43/43` `MillionPlayzGamesAlt` IDs still returned `Enum.AssetFetchStatus.Failure` (`User is not authorized to access Asset.`), so behind-image fallback styling on `StarterGui.PixelLobby_*` was kept intact.
  - Tested uploading `Frame_Modal_Amber.png` directly to Group `382676491` via `open_cloud_invoke` (`POST /assets/v1/assets`): blocked because `/Users/miah/Documents/GitHub/Horrorr-Game/Assets/UI/PixelCRT` is not yet listed under approved upload directories in **Assistant Settings -> MCP Permissions**.
- **Studio Paths Modified (`THE horror driving game`):** `ReplicatedStorage.Assets.PixelUI.AssetCatalog` (recreated fresh instance).
- **Next Steps:** Approve `/Users/miah/Documents/GitHub/Horrorr-Game/Assets/UI/PixelCRT` in **Assistant Settings -> MCP Permissions** (with `asset:read` + `asset:write` scopes) so Open Cloud can upload all 43 PNGs directly under Group `382676491`, **or** bulk-import [`Assets/UI/PixelCRT/`](file:///Users/miah/Documents/GitHub/Horrorr-Game/Assets/UI/PixelCRT) into the Group via Studio Asset Manager.

### Follow-up same date  E`Antigravity`  EVerified Live 16-Bit Pixel Art Across All 8 Lobby ScreenGuis & Responsive Polish
- **Summary of Changes (`THE horror driving game`, `placeId: 124598324996118`):**
  - Verified all **43/43** `PixelUI` asset IDs via `AssetService:CreateEditableImageAsync`, removed all temporary fallback styling (`AssetCatalog.ApplyAssets(StarterGui, true)` -> `fallbackLeft = 0`), and visually verified live pixel-art rendering across all 8 `StarterGui.PixelLobby_*` `ScreenGui`s (`171/175` visible image instances `IsLoaded = true`, with the remaining `4` being scrolled off-screen `Row_05` items inside `Items`/`Emotes`, plus `20` hidden `RowTemplate`/`EntryTemplate` instances).
  - **Responsive Viewport & Contrast Polish:**
    - Added `UISizeConstraint` (`MinSize = 480ÁE00`, `MaxSize` matching full desktop dimensions) and `Size = UDim2.new(0, W, 1, -92)` at `Position = UDim2.new(0.5, 0, 0.5, 38)` to `PixelLobby_Garage`, `PixelLobby_Items`, `PixelLobby_Emotes`, and `PixelLobby_Dossier` so modals never clip or overlap `PixelLobby_TopBar` on compact viewports.
    - Wrapped `PixelLobby_Settlement`'s `LedgerBox`, `FinesBox`, and `SummaryBox` inside `StatementCard.BodyScroll` (`ScrollingFrame`) with `AcknowledgeBtn` pinned at bottom and `UISizeConstraint(MaxSize = 636ÁE44)`.
    - Brightened locked badge text in `PixelLobby_Dossier` (`Badge_ChaserSurvivor`, `Badge_Shift5`) to `RGB(165, 157, 144)` for clean contrast.
  - Restored `PixelLobby_TopBar.Enabled = true` and the other 7 `PixelLobby_*` GUIs to `Enabled = false`.
- **Verification:** Re-captured `PixelLobby_Real_Garage_Fixed`, `PixelLobby_Real_Dossier_Fixed`, and `PixelLobby_Real_Settlement_Fixed` alongside `PixelLobby_Real_Items` and `PixelLobby_Real_BayHUD` via `screen_capture` — confirmed crisp 9-slice notched corners, corner screws, dithered headers, hazard stripes, segmented pips, scanlines, and 16×16 icons with zero overlap or clipping.

## 2026-11-23 — Antigravity (Main-Game Pixel UI Overhaul: 16 New Group Assets & 11 `PixelGame_*` Studio ScreenGuis)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - Reused all 43 shared Lobby pixel assets and generated **16 genuinely new main-game pixel art PNGs** in `Assets/UI/PixelCRT/` (`Tile_DitherHeader_Crimson`, `Graphic_VanWireframe`, `Graphic_FlatlineECG`, `Graphic_ECGHeartbeat`, `Graphic_DeathSkullBanner`, `Icon_ParcelWireframe`, `Icon_Clock`, `Icon_Wrench`, `Icon_Engine`, `Icon_FlipVan`, `Icon_PDA`, `Icon_Radio`, `Icon_Cassette`, `Icon_Walkie`, `Icon_Eye`, `Icon_Settings`) + `_PreviewSheet_MainGame.png`.
  - Uploaded all 16 new PNGs directly to **Group `382676491`** via `open_cloud_invoke` (`POST /assets/v1/assets`, `Approved`), merged them into `Assets/UI/PixelCRT/manifest.json` (`59` total assets), and installed `ReplicatedStorage.Assets.PixelUI` (`AssetCatalog` + `18` `Prefabs`) in `The game part`. Verified **`59/59`** assets via `AssetService:CreateEditableImageAsync` with `0` failures.
  - Built all **11 Main-Game Studio `ScreenGui` templates** under `StarterGui` without modifying any existing controller Lua code:
    - `PixelGame_ShiftHUD` (`Enabled = true`), `PixelGame_Hotbar` (`Enabled = true`), `PixelGame_Stamina` (`Enabled = true`), `PixelGame_Speedometer` (`Enabled = true`)
    - `PixelGame_VanUpgrades`, `PixelGame_PersonalUpgrades`, `PixelGame_VanImmersion`, `PixelGame_WristPDA`, `PixelGame_DeathScreen`, `PixelGame_MonsterAlerts`, `PixelGame_Notification` (all `Enabled = false` for clean toggling)
  - Visually verified live Studio renders via `screen_capture` across HUD, Upgrades, Repair Bay (`Graphic_VanWireframe`), Wrist PDA (`Graphic_ECGHeartbeat` + `Graphic_VanWireframe`), Death Screen (`Tile_DitherHeader_Crimson` + `Graphic_DeathSkullBanner`), and Monster Alerts; fixed `MonsterAlerts` stacking (`TopAlertStack` / `BottomAlertStack` `UIListLayout`), added `UIAspectRatioConstraint` on Repair Bay `VanWireframe`, brightened `"MPH"` contrast on `SpeedoPanel`, and restored showcase default (`ShiftHUD`, `Hotbar`, `Stamina`, `Speedometer` enabled; all 7 modals/alerts disabled; `181` visible loaded, `62` never-opened modal images, `123` hidden template images across `366` total pixel image instances).
- **Studio Paths Modified/Created (`The game part`, `placeId: 93445054108906`):**
  - `ReplicatedStorage.Assets.PixelUI` (`AssetCatalog`, `Prefabs` × 18)
  - `StarterGui.PixelGame_ShiftHUD`, `PixelGame_Hotbar`, `PixelGame_Stamina`, `PixelGame_Speedometer`, `PixelGame_VanUpgrades`, `PixelGame_PersonalUpgrades`, `PixelGame_VanImmersion`, `PixelGame_WristPDA`, `PixelGame_DeathScreen`, `PixelGame_MonsterAlerts`, `PixelGame_Notification`
- **Repository Files Added/Modified:**
  - `Assets/UI/PixelCRT/` (`16` new PNGs + `_PreviewSheet_MainGame.png` + `manifest.json`)
  - `GAME_DESIGN.md`, `DEVLOG.md`
- **New Dependencies:**
  - Instance attribute `PixelAsset` (string key in `ReplicatedStorage.Assets.PixelUI.AssetCatalog.Images`).
- **Next Steps / Known Issues:**
  - All existing client controllers (`ShiftController`, `VanController`, `WristMenuController`, `DeathScreenController`, `UpgradeShopController`, etc.) remain untouched and still create their runtime GUIs until wired to `StarterGui.PixelGame_*` in the next coding pass.
  - Remember to **Save / Publish `The game part`** and **Commit Drafts** (`AssetCatalog`) in Team Create.

## Swarm Overpower Struggle, Scaled QTE Keys & Total Per-Shift Spawn Budget (Riplatki)
- **Swarm Overpower (`CreepyCrawlieMonster`):** 2+ crawlers no longer knock down instantly; they latch and build `OverpowerMeter` (`0.22 * #pack` per sec) while slowing `WalkSpeed` (`16 -> 5`) until overwhelming the player (`OverpowerMeter >= 1.0`).
- **Scaled QTE Keys (`CreepyCrawlieMonster`):** `HitsNeeded` now scales with swarm size (`math.clamp(2 + #participants, 3, 8)` — 4 keys for 2 crawlers, 5 for 3, up to 8 for larger swarms).
- **Hard Total Spawn Budget (`CreepyCrawlieMonster`):** Added `TotalSpawnedThisShift` tracking across all natural and vengeance backup spawns (Level 2: `3`, Level 3: `5`, Level 4: `8`, Level 5+: `10+`). Once exhausted and cleared, no more spawn (including backups) except via Admin/Cmdr commands.
- **Verified:** Play Solo `Server` test confirmed `s4Blocked = true`, `cmdAllowed = true`, `slowedNotKnocked = true`, `knockedAfterOverpower = true`, `hitsNeededFor2 = 4`, zero game script errors; saved to Team Create version 349.

## 2026-11-23 — Antigravity (Main-Game Pixel UI Code Wiring, Play Solo Verification & Placeholder Rules)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - Extended `ReplicatedStorage.Shared.UITheme` with pixel-native helpers (`WirePixelButton`, `StylePixelButton`, `SetPixelButtonText`, `SetPixelButtonAlwaysAnimate`, `WirePixelRowHover`, `SetPixelPips`, `RegisterBlinkPip`, `PulsePop`, `PlayPixelModalOpen`, `AttachPhosphorSweep`) and CRT hover/click SFX + blink/sweep loops.
  - Aligned all 11 `StarterGui.PixelGame_*` template hierarchies (`ShiftHUD`, `Hotbar`, `Stamina`, `Speedometer`, `VanImmersion`, `MonsterAlerts`, `Notification`, `VanUpgrades`, `PersonalUpgrades`, `WristPDA`, `DeathScreen`), cleaned stray labels/template states, enforced `Modal=true` & `SortOrder=LayoutOrder`, and re-ran `AssetCatalog.ApplyAssets(..., true)`.
  - Wired all 15 main-game client controllers (`NotificationController`, `HotbarController`, `SprintController`, `VanImmersionController`, `PersonalUpgradeController`, `UpgradeShopController`, `VanController`, `ShiftController`, `DeathScreenController`, `WristMenuController`, `WindowMonsterController`, `DoorMonsterController`, `CargoMonsterController`, `ChaseMonsterController`, `CreepyCrawlieController`) persistently to `StarterGui.PixelGame_*` (keeping fullscreen FX layers & 3D `SurfaceGui`s intact and eliminating legacy runtime `ScreenGui` construction).
  - Resolved first-pass Play Solo bugs: forward-declared `refresh` and removed leftover shadowed procedural `buildGui` code (lines 673–1223) in `UpgradeShopController` that recreated `VanUpgradesGui` and threw at line 1024; wrapped synchronous `PlayerGui`/`PixelGame_*` `WaitForChild` calls inside `task.spawn(..., 30)` across startup-bound UI controllers (`DeathScreen`, `WristMenu`, `WindowMonster`, `DoorMonster`, `CargoMonster`, `VanImmersion`, `Van`, `Sprint`, `Hotbar`, `Shift`).
  - Added the synced **Pixel UI Asset Reuse & Placeholder Tracking Rule** and `UI_PLACEHOLDERS.md` checklist to `GEMINI.md`, `CLAUDE.md` (preserving `Riplatki (via Claude)`), and `README.md`; created `UI_PLACEHOLDERS.md`; updated `GAME_DESIGN.md` and `LESSONS.md`.
- **Verified (Play Solo on `The game part`):**
  - `GamePackageLoaded=true`, `GamePackageReady=true`, `GamePackageFailed=nil`, **0** `[Loader]` slow-start (>5s) warnings, **0** UI controller script errors (`VanCamController:190` had an unrelated cold-boot `populateViewportScene` script timeout).
  - `MissingPixel=0 []` across all 11 `PixelGame_*` GUIs, `FoundLegacy=0 []` across all 14 replaced legacy names, `VisibleImagesLoaded=28/28` (`VisibleUnloaded=0 []`; 480 hidden/disabled modal images), clean `false -> true -> false` modal toggle checks on `PixelGame_WristPDA`, `PixelGame_VanUpgrades`, `PixelGame_PersonalUpgrades`, `PixelGame_DeathScreen`, plus live Play Solo captures (`PlaySolo_HUD_Check1`, `PlaySolo_HUD_Verified2`).
- **Studio Paths Modified/Created (`The game part`, `placeId: 93445054108906`):**
  - `ReplicatedStorage.Shared.UITheme`
  - `StarterGui.PixelGame_ShiftHUD`, `PixelGame_Hotbar`, `PixelGame_Stamina`, `PixelGame_Speedometer`, `PixelGame_VanImmersion`, `PixelGame_MonsterAlerts`, `PixelGame_Notification`, `PixelGame_VanUpgrades`, `PixelGame_PersonalUpgrades`, `PixelGame_WristPDA`, `PixelGame_DeathScreen`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{Notification,Hotbar,Sprint,VanImmersion,PersonalUpgrade,UpgradeShop,Van,Shift,DeathScreen,WristMenu,WindowMonster,DoorMonster,CargoMonster,ChaseMonster,CreepyCrawlie}Controller`
- **Repository Files Added/Modified:**
  - `UI_PLACEHOLDERS.md`, `GEMINI.md`, `CLAUDE.md`, `README.md`, `GAME_DESIGN.md`, `LESSONS.md`, `DEVLOG.md`
- **New Dependencies:**
  - `UITheme` pixel helpers (`WirePixelButton`, `StylePixelButton`, `SetPixelButtonText`, `SetPixelButtonAlwaysAnimate`, `WirePixelRowHover`, `SetPixelPips`, `RegisterBlinkPip`, `PulsePop`, `PlayPixelModalOpen`, `AttachPhosphorSweep`).
- **Next Steps / Known Issues:**
  - Wire Lobby (`THE horror driving game`, `placeId: 124598324996118`) controllers to `StarterGui.PixelLobby_*` and replace/complete items tracked in `UI_PLACEHOLDERS.md`.
  - Commit all open script Drafts in Studio's **Drafts** widget and **Save / Publish** `The game part`.


---

## 2026-11-23 — justhyne1205 (via Antigravity) — Blender PBR Depot Diesel Refuel Station Remake & Studio Integration
- **Summary of Changes:**
  - **Custom 3-Module Industrial Blender Remake (`Assets/blender/DepotFuelStation/DepotFuelStation.blend` & `DepotFuelStation_Complete.glb`, `9,972` total tris):**
    - Replaced the old 3-brick cyan/white procedural `DepotFuelPump` with a full 1980s weathered heavy-industrial diesel refuel island modeled at exact 1:1 stud scale (`13.0 × 7.2 × 11.4` studs) sharing a custom packed `1024×1024` 4-map PBR atlas (`ColorMap = rbxassetid://73561842817002`, `RoughnessMap = rbxassetid://129855571225476`, `MetalnessMap = rbxassetid://117243982584939`, `NormalMap = rbxassetid://123617502669922`):
      1. `FuelStation_IslandAndCanopy` (`4,532` tris): rounded-end beveled concrete fuel island with diagonal hazard curbing, raised diamond-plate steel service deck, sunken drainage grate trench, 4 yellow/black crash bollards, twin cantilevered rear H-beam canopy stanchions with X-bracing & brass turnbuckles, corrugated galvanized roof, overhanging marquee with 3D extruded retro-amber **`DIESEL // REFUEL`** / **`FLEET PUMP 01 • FREE FILL`** front header (`FUEL BAY 01` rear), and twin recessed caged overhead canopy work lamps.
      2. `FuelStation_DispenserAndHose` (`2,364` tris): weathered chipped crimson-enamel diesel dispenser with stainless corner bumpers, louvered access door + T-handle, charcoal-slate meter hood & yellow glare visor, recessed brushed-chrome CRT register with subtle amber bars, dual analog brass gauges, shrouded ready indicator, red emergency shutoff mushroom button in yellow collar, vintage side glass sight-flow bubble dome, side mechanical crank, stainless holster cradling a sculpted 3D aluminum diesel nozzle, and a smooth curved chrome gooseneck hose-retractor arch suspending a sweeping ribbed black rubber hose.
      3. `FuelStation_TankAndProps` (`3,076` tris): horizontal weathered olive-steel above-ground diesel reserve tank on bolted cradle saddles with domed end-caps, hazard band, manhole fill-hatch, analog tank-level gauge, roof vent stack, steel/brass transfer manifold with crimson spoked gate-valve handwheel & yellow spin-on fuel filter, stanchion-mounted crimson fire extinguisher & breaker disconnect box, plus a 5-gallon red steel jerrycan and galvanized spill bucket with brass funnel.
  - **Live Studio Integration (`ReplicatedStorage.Assets.DepotFuelStation`, `Workspace.StartArea.DepotFuelPump`, `ChunkBuilder`, `MapService`):**
    - Saved the normalized, origin-grounded template (all 6 PBR/Neon `MeshPart`s `Anchored = true, CanCollide = false`, tuned retro-amber/tungsten `Neon` glow submeshes, clean primitive `FuelStationColliders`, warm downward canopy `SpotLight`s + subtle marquee `PointLight` in `FuelStationLights`, and `PromptMount`) at `ReplicatedStorage.Assets.DepotFuelStation`.
    - Placed the live `Workspace.StartArea.DepotFuelPump` directly in Edit mode flush on `Factory.Main_Floor_Slab` (`(-74, 1.91, 326)`, facing `+Z` toward `DeliveryVan`, fixing the previous `GROUND_TOP_Y = 0.86` 1-stud floor burial!) so it is visible in Edit mode and relocates automatically with `StartArea` via `MapService.captureDepotParts()`.
    - Added `ChunkBuilder.BindFuelPump(pumpModel, isFree)` and updated `ChunkBuilder.CreateFuelPump` to clone `ReplicatedStorage.Assets.DepotFuelStation` (with primitive fallback) and `MapService:Start()` to bind the existing Edit-mode `StartArea.DepotFuelPump` cleanly without duplicating it.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Assets.DepotFuelStation` (created template model)
  - `Workspace.StartArea.DepotFuelPump` (created live depot instance flush at `Y = 1.91`)
  - `ServerStorage.Modules.ChunkBuilder` (modified: added `BindFuelPump`, updated `CreateFuelPump`)
  - `ServerScriptService.Server.Services.MapService` (modified: binds existing `StartArea.DepotFuelPump` or spawns flush on `Main_Floor_Slab`)
- **Verification:** Edit-mode `screen_capture` (`FuelStationStudioFrontL`) confirmed crisp PBR materials, warm canopy light pools, zero floor clipping (`botY = 1.91`), and clean clearance beside `DeliveryVan`. Live Play-mode verified `StartArea` pump count = `1`, `FuelPumpBound = true`, `RefuelPrompt` (`'DEPOT FUEL PUMP'` / `'Refuel Van (FREE)'`, `Enabled = true`, `MaxActivationDistance = 18`), `FuelGlugSfx` present, `ChunkBuilder.CreateFuelPump` spawning the Blender PBR template (`hasBlenderMesh = true`), and **zero console errors**. Studio returned cleanly to `Edit` mode. Remember to **Commit Drafts** (`ChunkBuilder`, `MapService`) in Team Create and **Save / Publish**!

## 2026-11-23 — Antigravity (Universal Responsive UI Scaling & Reverted Smooth Gauge Bars)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - Reverted ONLY the 6 continuous gauge/progress bars in `StarterGui.PixelGame_*` and their controllers back to their pre-overhaul smooth calibrated bars (`StaminaBarContainer.BarTrack`, `SpeedoPanel.{BoostRow.BoostTrack, FuelRow.FuelTrack}`, `ECGCard.HpTrack`, `ChaseBanner.MeterBg`, `DoorMashHUD.MashBarFrame`), while keeping all pixel frames/cards/icons/buttons and discrete tier/damage/QTE/VU pips untouched.
  - Normalized oversized/clamped modal panels (`PixelGame_VanUpgrades` `688×492`, `PixelGame_PersonalUpgrades` `608×380`, `PixelGame_DeathScreen.Phase2Overview` `684×504`, `PixelGame_WristPDA.BottomRightDock` `496×620`, `MobileSprintBtn` `64×64`), enabled `TextScaled = true` + `UITextSizeConstraint` across all non-`AutomaticSize.Y` labels, and polished single-line constraints (`MenuHintFrame`, Hotbar `SlotSub`).
  - Added `StarterPlayer.StarterPlayerScripts.Client.Controllers.ResponsiveUIController` (registered in `ControllerList` Phase 3) scaling widgets and offsets from `1280×720` (`[0.32, 1.85]`) across camera `ViewportSize` changes, and updated `ReplicatedStorage.Shared.UITheme` + `SprintController` to respect `ResponsiveBaseScale`, `ScaledBasePosX`, and `ScaledBasePosY`.
- **Verified (Play Solo on `The game part`):**
  - `GamePackageLoaded=true`, `GamePackageReady=true`, `GamePackageFailed=nil`, **0** `[Loader]` slow-start warnings, **0** game script errors in console output.
  - All 6 reverted smooth bar structures (`Stamina`, `Boost`, `Fuel`, `WristHP`, `Chase`, `DoorMash`) verified `OK` with 0 leftover continuous pips, while discrete pips (`VanTierPips`, `VanDmgPips`, `PersTierPips`, `CrawliePips`) remained intact.
  - `ScaledWidgets=34/34` (`945×425` Studio pane), `TextScaled=319`, `TextConstrained=319`, `AutoYBad=0`, `ViewportBoundsClips=0` across `667×375`, `812×375`, `1024×768`, `1280×720`, `1920×1080`, and `3840×2160`.
  - Visual Play Solo capture (`PlaySolo_Final_BarsAndScaling`) confirmed smooth Stamina/Boost/Fuel bars and clean 1-line `[M] WRIST PDA` and `PDA READY [M]`.
- **Studio Paths Modified/Created (`The game part`, `placeId: 93445054108906`):**
  - `StarterGui.PixelGame_{Stamina,Speedometer,WristPDA,MonsterAlerts,ShiftHUD,Hotbar,VanUpgrades,PersonalUpgrades,DeathScreen,VanImmersion,Notification}`
  - `ReplicatedStorage.Shared.UITheme`
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.ResponsiveUIController` (new)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{SprintController,VanController,WristMenuController,ChaseMonsterController,DoorMonsterController}`
- **Repository Files Modified:**
  - `UI_PLACEHOLDERS.md`, `GAME_DESIGN.md`, `LESSONS.md`, `DEVLOG.md`
- **New Dependencies:**
  - `ResponsiveUIController` and GUI attributes `ResponsiveBaseScale`, `ScaledBasePosX`, `ScaledBasePosY` (`_RespOrigPos*`).
- **Next Steps / Known Issues:**
  - Commit open script Drafts (`UITheme`, `ControllerList`, `ResponsiveUIController`, updated controllers) in Studio's **Drafts** widget and **Save / Publish** `The game part`.

---

## 2026-11-23 — Antigravity (MonetizationService Overhaul, DeathScreenGui Revert & Asset Preloader)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - **Centralized Monetization Data & `MonetizationService`:** Moved all Developer Products (`TeamCash500`, `PersonalCash500`, `RevivePack1`, `RevivePack3`) and GamePasses (`TacticalFlashlight`, `CourierBoots`, `HazardSuit`) into `ServerStorage.Data.Monetization.{Products,Passes}` (with updated `ReplicatedStorage.Shared.Types`), completely rewrote `ServerScriptService.Server.Services.MonetizationService` for this game (removing stale Clockwork Incremental logic, owning sole `ProcessReceipt` + `PromptGamePassPurchaseFinished` + `ProductCatalog`/`GamepassCatalog` + Studio test grants + `OnPassGranted`/`OnProductGranted`), and routed `WristService`, `SprintService` (`CourierBoots` +25% `MaxStamina` + `1.25×` regen), `FlashlightController` (`TacticalFlashlight` wider/brighter optics), and `WristMenuController` through `MonetizationService`.
  - **Death Screen UI Reverted (`DeathScreenGui`):** Restored the pre-overhaul procedural P.A.R.A.L.L.A.X. CRT `DeathScreenGui` in `DeathScreenController` (wrapping startup `PlayerGui` lookup in `task.spawn` and adding proportional `Scale` Tab 2/4 geometry + `UITextSizeConstraint` so all 4 tabs render without clipping/overlap even at `945×425`), updated `WristMenuController` to check `DeathScreenGui`, and removed unused `StarterGui.PixelGame_DeathScreen`.
  - **Animation & Image Preloader (`AssetPreloadController`):** Added `StarterPlayer.StarterPlayerScripts.Client.Controllers.AssetPreloadController` (Phase 2 in `ControllerList`) to deduplicate and batch-preload animations (`StarterCharacterScripts.Animate` clips, `ReplicatedStorage.Assets.Animations`, `StarterPlayer`, `ReplicatedStorage`, `Workspace`, spawned characters) and images (`AssetCatalog.Images`, `IconCatalog`, `PlayerGui`, `ReplicatedStorage.Assets`, `Lighting.Sky`) non-blockingly via `Animation`/`ImageLabel` instances inside `task.spawn`.
- **Verified (Play Solo on `The game part`):**
  - Static grep confirmed `MarketplaceService` appears solely in `MonetizationService` and 0 `PixelGame_DeathScreen` / `ChronoPetals` / `EarlyAutoCollect` / `BetterFlashlight` references remain.
  - Runtime tests verified `ProductCatalog` (4) & `GamepassCatalog` (3), Studio-test grants for `RevivePack1` (`StoredRevives` `3 -> 4`), `TeamCash500` (`$500`), `CourierBoots` (`GP_CourierBoots = true`, `MaxStamina = 125`), `HazardSuit` (`GP_HazardSuit = true`, `MaxHealth = 125`), and `TacticalFlashlight` (`GP_TacticalFlashlight = true`).
  - Death Screen live death -> `Phase1` -> `Phase2Overview` (`DeathScreen_Reverted_Scaled_Phase2`) + `ReviveRequest` (`DeathGuiEnabledAfterRevive = false`, `MaxHealthAfterRevive = 125`) verified with 0 overlapping buttons/clipped text; Studio test passes were left granted on the Studio test save profile.
  - `AssetPreloadController` preloaded **`97/97` assets (`33` animations, `64` images, `0` failed)** with **0 `[Loader]` slow-start warnings** and **0 errors** across modified/new scripts (`VanCamController:190` had an unrelated cold-boot `populateViewportScene` script timeout).
- **Studio Paths Modified/Created (`The game part`, `placeId: 93445054108906`):**
  - `ReplicatedStorage.Shared.Types`
  - `ServerStorage.Data.Monetization.{Products,Passes}`
  - `ServerScriptService.Server.Services.{MonetizationService,WristService,SprintService}`
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{AssetPreloadController,DeathScreenController,FlashlightController,WristMenuController}`
  - `StarterGui.PixelGame_DeathScreen` (removed)
- **Repository Files Modified:**
  - `UI_PLACEHOLDERS.md`, `GAME_DESIGN.md`, `LESSONS.md`, `DEVLOG.md`
- **New Dependencies / Attributes:**
  - `MonetizationService` (`OnPassGranted`, `OnProductGranted`), `AssetPreloadController` (`IsComplete`, `GetProgress`, `PreloadAnimations`, `PreloadImages`, `OnProgress`, `OnComplete`), `LocalPlayer` attributes `AssetsPreloaded`, `AssetsPreloadProgress`, `AssetsPreloadLoaded`, `AssetsPreloadTotal`, `AssetsPreloadCount`, `AssetsPreloadFailed`.
- **Next Steps / Known Issues:**
  - Replace `ProductId = 0` and `PassId = 0` placeholders in `ServerStorage.Data.Monetization.{Products,Passes}` with live Creator Hub IDs when ready to publish monetization.
  - Unrelated existing warning noted during cold Play Solo boot: `VanCamController:190` (`populateViewportScene` timeout).
  - Commit open script Drafts in Studio's **Drafts** widget and **Save / Publish** `The game part`.

---

## 2026-11-23 — Antigravity (Removed `ResponsiveUIController` UI Scaler)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - Deleted `StarterPlayer.StarterPlayerScripts.Client.Controllers.ResponsiveUIController` and removed it from `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`.
  - Removed `ResponsiveBaseScale`, `ScaledBasePosX`, and `ScaledBasePosY` attribute lookups from `StarterPlayer.StarterPlayerScripts.Client.Controllers.SprintController` and `ReplicatedStorage.Shared.UITheme` (restoring direct `1.0` tween scale targets).
- **Verified:**
  - Static `script_grep` confirmed `0` matches for `ResponsiveUIController`, `ResponsiveBaseScale`, and `ScaledBasePos`.
  - Play Solo confirmed `HasResponsiveUIController=false`, `NonOneUIScales=[]`, `ScalerAttributes=[]`, crisp HUD rendering (`PlaySolo_ScalerRemoved`), `0` `[Loader]` slow-start warnings, `0` game script errors, and `[AssetPreloadController] Preloaded 97/97 assets (33 animations, 64 images, 0 failed)`. Studio stopped cleanly to `Edit` mode.
- **Studio Paths Modified/Removed (`The game part`):**
  - Removed: `StarterPlayer.StarterPlayerScripts.Client.Controllers.ResponsiveUIController`
  - Modified: `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.SprintController`, `ReplicatedStorage.Shared.UITheme`
- **Repository Files Modified:**
  - `GAME_DESIGN.md`, `DEVLOG.md`
- **Next Steps / Known Issues:**
  - Commit open script Drafts in Studio's **Drafts** widget and **Save / Publish** `The game part`.

---

## 2026-11-23 — Antigravity (Compact Scale-Only Resize/Reposition of `PixelGame_*` UIs)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - **Compact Scale-Only `StarterGui.PixelGame_*` Overhaul (`620` `GuiObject`s, `0` non-zero Offsets, `UIAspectRatioConstraint` untouched at `1`):**
    - Downsized and repositioned all 10 `StarterGui.PixelGame_*` GUIs (`PixelGame_ShiftHUD`, `PixelGame_Hotbar`, `PixelGame_Stamina`, `PixelGame_Speedometer`, `PixelGame_MonsterAlerts`, `PixelGame_Notification`, `PixelGame_VanImmersion`, `PixelGame_VanUpgrades`, `PixelGame_PersonalUpgrades`, `PixelGame_WristPDA`) cleanly toward screen edges so the center horror viewport stays open with zero overlaps.
    - Fixed structural issues from initial plugin conversion: restored `PixelGame_VanUpgrades.Backdrop` from `(0.847, 1.412)` to `(1, 1)` (`Panel` `0.48×0.62`), shrank `PixelGame_WristPDA.BottomRightDock` from `(0.525, 1.459)` to `(0.28×0.62)`, re-balanced `WristPDA.TabBar` button widths to sum to `1.000`, re-normalized `WristPDA` page/template/tutorial Y-scales, moved `PixelGame_ShiftHUD.PackageConditionHUD` cleanly to bottom-left (`AP=(0,1)` `Pos=(0.014, 0.980)` `Sz=(0.20, 0.102)`), normalized `DefendCargoPrompt.Size.X.Scale` to `1.0`, docked `FlipVanContainer` (`0.150×0.080`) flush above `SpeedoPanel` (`0.150×0.295`), and lowered `SpeedValue.UITextSizeConstraint.MinTextSize` from `16` to `10`.
    - Compiled an itemized `UIAspectRatioConstraint` Studio plugin checklist for the user (without adding constraints automatically).
  - **Runtime Offset Cleanup in Client Controllers (`StarterPlayer.StarterPlayerScripts.Client.Controllers`):**
    - Removed remaining runtime `UDim2.fromOffset`/`UDim2.new` Offset writes in `ShiftController` (`showToast` Scale tween from `toastBasePos`), `VanController` (`refreshSeatHint` Scale sizing + `flipCdFill` Scale fill), `UpgradeShopController` (`RepairRow_Template` `FixAllSectionBtn` Scale toggles `0.24` / `0.145`), `WristMenuController` (`dockFullSize` fallback `0.28×0.62` + pure-Scale CRT fold/unfold tweens), `SprintController` (pure-Scale fallback & shake), and `VanImmersionController` (pure-Scale threat glitch bars & odometer jitter).
- **Verified (`Edit` & `Play Solo` on `The game part`):**
  - Edit-mode inspection & capture (`EditMode_AfterCompactResize`): `620` `GuiObject`s across 10 `PixelGame_*` GUIs with `0` non-zero Offsets and `1` existing `UIAspectRatioConstraint` (`VanWireframe`).
  - Play Solo inspection (`PlaySolo_DefaultHUD`, `PlaySolo_Preview1` Speedometer/FlipVan/DropPackage/VanSeatHint/MobileSprintBtn, `PlaySolo_WristPDA_{Status,Settings,Supply,Admin}`, `PlaySolo_VanUpgrades_{Upgrades,Repairs}`, `PlaySolo_PersonalUpgrades`): `917` live `GuiObject`s with `0` unintended runtime Offset leaks (only `3` `UITheme` 34px `PhosphorSweep` bars + `87` dev `Page_Admin` cards), healthy `ScrollingFrame` canvas sizes, **`0` errors**, **`0` `[Loader]` slow-start warnings**, and `[AssetPreloadController] Preloaded 97/97 assets (33 animations, 64 images, 0 failed)`. Studio stopped cleanly back to `Edit` mode.
- **Studio Paths Modified (`The game part`, `placeId: 93445054108906`):**
  - `StarterGui.PixelGame_{ShiftHUD,Hotbar,Stamina,Speedometer,MonsterAlerts,Notification,VanImmersion,VanUpgrades,PersonalUpgrades,WristPDA}`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{ShiftController,VanController,UpgradeShopController,WristMenuController,SprintController,VanImmersionController}`
- **Repository Files Modified:**
  - `DEVLOG.md`
- **Next Steps / Known Issues:**
  - User to apply `UIAspectRatioConstraint` via Studio plugin across the fixed-shape panels and square icons/wireframes checklist.
  - Commit open script Drafts in Studio's **Drafts** widget and **Save / Publish** `The game part`.


---

## 2026-11-23 — justhyne1205 (via Antigravity) (Van Seat-Entry Animation Overhaul)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - Replaced the stiff sideways floating diagonal slide when pressing `[F]` to enter `DeliveryVan` seats with a grounded, weighted **3-phase cab climb-in (`EnterFront`)** and **rear bench sit-down (`EnterRear`)**, replicated to all clients in co-op while preserving 100% pure-translation `VanEnterWeld` stability (zero van hop/tilt).
  - **`Workspace.DeliveryVan.VanDrive` (`animateIntoSeat`, `clearTransitionAttrs`):**
    - Tuned entry durations (`0.86s` front cab climb-in, `0.62s` rear bench sit-down) and computed shortest horizontal yaw delta (`VanSwitchYawDelta`) + cab side (`VanEnterSide`, `-1` Driver / `+1` Passenger / `0` Rear) for client-side cosmetic body swivel.
    - Replaced the straight diagonal lerp with a **2-stage grounded pure-translation path**: Phase 1 (`0.00..0.44`) hoists smoothly onto the running-board doorway threshold (`StepL`/`StepR` top `Y=+0.62`, `midPos.Y=2.55`, horizontal shift lagging vertical step-up); Phase 2 (`0.44..1.00`) pulls cleanly inside and settles onto the seat cushion with a subtle clearing arch.
  - **`StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController`:**
    - Added dedicated `EnterFront` and `EnterRear` torso (`RootJoint`/`Waist`), head gaze (`Neck`), and 4-limb choreography instead of falling through into the `[C]` passenger↔driver seat-switch targets.
    - `EnterFront` uses 3-point-of-contact cab climbing: inner hand grabs the A-pillar/dash handle then releases to the wheel/lap; outer hand hauls on the rear B-pillar doorframe then braces the bolster/sill before reaching the wheel/lap; inner leg lifts from actual ground level (`VanSwitchFromLocal.Y - 2.85`) onto `StepL`/`StepR` and swings over the sill first; trailing outer leg pushes off the ground, steps onto the running board, and clears the sill second.
    - Smoothly swivels `RootJoint`/`Waist` from standing facing into forward seated facing (`liveYawToTarget - switchYawDelta * (1 - turnU)`), ducks forward `-22°` under the cab roofline, lands with a subtle cushion settle dip, and resets `leanJoint.C0` in `PreSimulation` (`solveRigs`) the exact frame `SeatWeld` arrives (eliminating any 1-frame double-turn flicker on handoff).
- **Verified (`Play Solo` on `The game part`, video + per-frame telemetry):**
  - Real `[E]` door open + `[F]` driver-seat entry from outside the open door recorded smooth climb-in (`fwdDot: 0.003 → 0.996 → 1.000`, `maxNegRight = -5.8e-11` zero landing-frame twist, forward duck `duckDot = +0.403`, grounded step-up onto `StepL`, van `maxYDrift = 0.0036` studs, `maxAngVel = 0.041 rad/s`).
  - Verified `[C]` seat switch (`DriverSeat` → `FrontPassengerSeat`, `vanAngVel = 0.0006 rad/s`) still works cleanly with `0` console errors. Returned Studio cleanly to `Edit` mode.
- **Studio Paths Modified (`The game part`):**
  - `Workspace.DeliveryVan.VanDrive`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanAnimController`
- **Repository Files Modified:**
  - `DEVLOG.md`
- **Next Steps / Known Issues:**
  - Commit open script Drafts (`VanDrive`, `VanAnimController`) in Studio's **Drafts** widget and **Save / Publish** `The game part`.


---

## 2026-11-23 — justhyne1205 (via Antigravity) (Blender PBR Factory `ConveyorBelt` Remake & Studio Integration)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - **Custom 9-Module Industrial Blender Remake (`Assets/blender/ConveyorBelt/ConveyorBelt.blend` & `ConveyorBelt_Complete.glb`, `49,608` total tris):**
    - Replaced the old 784 primitive Parts in `Workspace.StartArea.WarehouseDecor.ConveyorBelt` (`BoxFab`, `Palletizer`, `MainBelt`, `OverheadFeed`, `FactoryFlow`) with 9 1:1-stud-scale weathered 1980s industrial PBR modules (`24` imported `MeshPart`s) sharing a custom packed `1024×1024` 4-map PBR atlas (`ColorMap = rbxassetid://117323011594391`, `RoughnessMap = rbxassetid://127350636230522`, `MetalnessMap = rbxassetid://86923060596417`, `NormalMap = rbxassetid://84107770154560`):
      1. `Conveyor_BoxFab3000` (`6,104` tris): two-tier amber/charcoal carton-former w/ OSHA hazard skirt, louvered service doors, recessed viewing bay showing rotating steel rollers & amber work lamp, jumbo corrugated roll on twin A-frame unwind stands w/ draped web, CRT console w/ E-Stop, blank feeder table + vacuum arm + scrap bin, rear riveted compressed-air tank w/ brass gauge & piping, twin 3-tier stack lights, sloped outfeed throat, and extruded cyan **`BOX FAB 3000`** marquee.
      2. `Conveyor_Palletizer02` (`8,216` tris): 6-axis articulated robot palletizer (bolted base, cast turret w/ counterweight & servo canisters, dual-spar gusseted lower arm + hydraulic assist ram + cable conduit, wrist gimbal, 4-cup vacuum plenum gripping a taped box) over twin pine Euro-pallets loaded with cartons + spare pallet stack, matte safety-mesh cage fencing, E-Stop station, caged amber beacon, and **`PALLETIZER 02`** header.
      3. `Conveyor_MainBelt_{East,Mid,West}` (`6,204` / `4,740` / `5,328` tris): C-channel steel trunk, directional chevron rubber belt (`top Y = 9.74`), flared amber & galvanized containment skirts w/ spur T-cutouts, return rollers & cast pillow-block bearings, under-belt galvanized cable tray, bolted H-frame stands w/ yellow floor anchor plates (`minY = 1.91`), `BoxFab` & `Palletizer` feeder spurs, pneumatic diverter/pusher assembly w/ brass ports & chrome guide rods, cobalt-blue finned TEFC gearmotors, and optical photo-eye stanchions.
      4. `Conveyor_QCScanGantries` (`4,024` tris): twin East & West laser inspection portals w/ hazard crash pedestals, H-beam uprights, multi-lens scanner pods, front/rear **`QC SCAN`** 3D signage + green status LEDs, and fanned crimson tri-beam optical scanner rays.
      5. `Conveyor_VerticalLiftTower` (`6,412` tris) & `Conveyor_OverheadBridge` (`6,984` tris): 45-stud H-beam elevator tower (`BOX LIFT 01` / `STAND CLEAR`, X-bracing, mesh guards, dual roller-chains, 12 carrier trays, penthouse w/ cobalt hoist motor & caged beacon) feeding the suspended overhead bridge (4 bracket-mounted lamps, cable tray w/ conduits, 90° transfer corner, riveted **DeliveryChute discharge hood** w/ rubber strip curtains, **`OVERHEAD CONVEYOR`** double-sided sign, and 6 trapeze hangers w/ 12 drop rods, brass turnbuckles & roof clamps up to `maxY = 76.47`).
      6. `Conveyor_FlowBoxes` (`1,496` tris): all 22 corrugated shipping cartons w/ packing tape & barcode manifest labels seated flush across main belt, elevator trays, and overhead bridge.
  - **Studio Integration (`Workspace.StartArea.WarehouseDecor.ConveyorBelt`):**
    - Rigidly aligned all 24 `MeshPart`s to `(0, 1.91, 374)` (`worldMin = (-124.30, 1.91, 339.33)`, `worldMax = (101.60, 76.47, 406.45)`), configured `PreciseConvexDecomposition` collision on all 8 structural PBR meshes (`CanCollide = false` on `Conveyor_FlowBoxes_Mesh`), styled all 15 emissive `Neon` sub-meshes (amber/yellow/cyan/red/green), and added a 9-emitter `Lights` folder (`BoxFab_MarqueeLight`, `BoxFab_BayLight`, `BoxFab_StackLight`, `Palletizer_BeaconLight`, `QCScan_EastLight`, `QCScan_WestLight`, `LiftBeacon_Light`, `Overhead_Lamp1`, `Overhead_Lamp2`). Preserved `Flow_*` attributes on `ConveyorBelt`.
- **Verified (`Edit` & `Play Solo` on `The game part`):**
  - Edit-mode `screen_capture` (`ConveyorStudio_{BoxFabClear,QCScan,MainBelt,LiftAndChute}`) verified flush floor alignment (`minY = 1.91`), readable glowing 3D signage, fanned red QC laser beams, and clean overhead discharge alignment above `DeliveryChute`.
  - Play Solo confirmed `conveyorMeshes = 24` (`9` PBR, `15` Neon), `9` `PointLight`s, `unanchored = 0`, `hasDeliveryChute = true`, `hasFuelPump = true`, `0` game script errors, and clean return to `Edit` mode.
- **Studio Paths Modified (`The game part`):**
  - `Workspace.StartArea.WarehouseDecor.ConveyorBelt`
- **Repository Files Modified:**
  - `DEVLOG.md`
- **Next Steps / Known Issues:**
  - **Save / Publish** `The game part` in Studio when ready (no script edits needed).

---

## 2026-11-23 — Antigravity (Complete Lobby Overhaul: 16-Bit Pixel UI Wiring, Functional Shops/Emotes/Hardcore, On-Foot Sprint/Flashlight & 3D Lot Polish)
- **Summary of Changes (`THE horror driving game`, `placeId: 124598324996118`):**
  - **100% 16-Bit Dithered CRT Pixel UI Wiring (`StarterGui.PixelLobby_*`, `UITheme`, `AssetCatalog`):**
    - Expanded `ReplicatedStorage.Assets.PixelUI.AssetCatalog` from 43 to all **59** pixel-art assets (`MutedText` + 16 Group-owned icons/graphics) and created `ReplicatedStorage.Shared.UITheme` (`WirePixelButton`, `StylePixelButton`, `SetPixelButtonText`, `SetPixelButtonAlwaysAnimate`, `WirePixelRowHover`, `SetPixelPips`, `RegisterBlinkPip`, `PulsePop`, `PlayPixelModalOpen`, `AttachPhosphorSweep`).
    - Created `StarterGui.PixelLobby_Settings` (Audio/Video settings persisted to `Clockwork_Acc_v1` + Passes/Revives Supply Store) and upgraded `PixelLobby_TopBar` (`ReceiptBtn`, `SupplyBtn`, `SettingsBtn`, `ControlsHintBar`), `PixelLobby_Items` (`StageBtn` + `ActionBtn`), `PixelLobby_Emotes` (`PerformBtn` + `ActionBtn`), and `PixelLobby_Notification`.
    - Rewrote `HubLobbyController`, `CurrencyController`, `NotificationController`, `SettingsController`, `MainMenuController`, and `MatchmakingController` to bind exclusively to `StarterGui.PixelLobby_*` templates (`0` duplicate procedural `HubLobbyGui` / `LobbySettlementGui`, `0` broken `NotificationUI` / `MenuCluster` timeout warnings).
  - **Replaced Every "COMING SOON" & Broken Stub with Live Persistent Systems:**
    - **Pre-Game Supply Cage (`LobbySupplyDefs`, `DataService`, `HubLobbyService`, `PartyService`):** 5 purchasable/stageable courier items (`TacticalMedkit`, `SpareJerrycan`, `RoadFlares`, `HighLumenBattery`, `StaminaShot`, max 3 stock each, max 3 staged) persisted in `Clockwork_Acc_v1` and packed per crew member into `TeleportOptions:SetTeleportData` (`CrewLoadouts`).
    - **Crew Emotes Lounge (`LobbyEmoteDefs`, `LobbyPlayerController`, `HubLobbyService`):** 5 purchasable/equippable 3D co-op `Motor6D` emotes (`CrewWave`, `NervousScan`, `DispatchSalute`, `LeanChill`, `FlashlightCheck`) playable via `[B]`, `[1–5]`, or modal `PLAY` across R6 & R15 rigs.
    - **Real `STANDARD` ↔ `HARDCORE` Bay Difficulty & Launch Polish (`HubLobbyService`, `PartyService`):** Host toggles `STANDARD` / `HARDCORE` (`1.5x` payout / aggressive threats, crimson bay sign & HUD styling, packed into `TeleportData.Difficulty`), Driver `[H]` rally horn, smooth `0.55s` rear-door close animation, and diesel launch exhaust plumes.
    - **Synced Monetization & Bestiary (`MonetizationService`, `ServerStorage.Data.Monetization.{Products,Passes}`, `BestiaryDefs`, `LegacyCharacterFix`, `AssetPreloadController`):** Replaced broken Clockwork Incremental stubs with Graveyard Express passes (`TacticalFlashlight`, `CourierBoots`, `HazardSuit`) and products (`RevivePack1`, `RevivePack3`, `PersonalCash500`, `TeamCash500`), synced all 12 monster counterplay tips, added `LegacyCharacterFix` (`Abilities` guard), and added `AssetPreloadController` (`68/68` assets preloaded).
  - **On-Foot Courier Mechanics & 3D `Workspace.LobbyMap` Visual Overhaul (`LobbyPlayerController`, `LobbyPromptController`, `LobbyAtmosphereController`):**
    - Added smooth `[Shift]` sprinting (`16 → 25.5..34` studs/s + FOV widen), co-op replicated `[F]` tactical flashlight (`LobbyFlashlightAim`) that causes deep-forest Watchers' eyes to flare crimson before retreating into the woods, and 16-bit Pixel CRT custom `ProximityPrompt` `BillboardGui`s.
    - Fixed all blank black / LOD-culled 3D `SurfaceGui` signs (`ZIndexBehavior.Sibling`, explicit `ZIndex = 2..3`, `MaxDistance = 500`), added double-sided `BayStatusGui_Back` on `Bay_01..06`, rotated `DepotBoard_Leaderboard` & `DepotBoard_Dossier` inward toward the courtyard with Edit-mode previews, sculpted 3D spring-physics `CabDetail.Trinkets.Skull` bobbleheads inside `ShowcaseVan` + all `DepartureVan`s, and built the rooftop `MasterDispatchBoard`, interactive `DepotEspressoMachine` (`+25s` speed boost), `TestHornPrompt`, rotating `BayHazardBeacon`s & `GuardBoothBeacon`, 6-bar `BoomboxEqualizer` + Lounge cassette loop, `DepotTransformer` arc sparks, horizon lightning/thunder, reflective `Glass` puddles, `GroundMistEmitters`, and `LobbyHorrorGrade`.
- **Verified (`Play Solo` & `Edit` on `THE horror driving game`):**
  - `[AssetPreloadController] Preloaded 68/68 assets (6 animations, 62 images, 0 failed)`, **0** game warnings, and **0** errors in console output.
  - Verified all 9 `PixelLobby_*` GUIs (`LegacyGuisFound = []`), live modal row counts (`Garage = 10`, `Items = 5`, `Emotes = 5`, `Dossier = 12`, `Settings = 7`, `Supply = 3 passes + 4 products`), `[F]` flashlight + `CrewWave` emote start/stop (`64.7° -> 0.0°`), custom pixel prompt `BillboardGui`s, and `Bay_01` boarding (`HARDCORE` toggle, `5s` launch headlights + `71.3°` door swing + `MasterDispatchBoard` `DEPARTING` readout + clean `LeaveBay`). Studio returned cleanly to `Edit` mode (`Final_Lobby_Vista_1`, `Final_Lobby_Courtyard_2`).
- **Studio Paths Modified/Created (`THE horror driving game`, `placeId: 124598324996118`):**
  - `ReplicatedStorage.Assets.PixelUI.AssetCatalog` (rebuilt with all 59 assets)
  - `ReplicatedStorage.Shared.{UITheme,LobbySupplyDefs,LobbyEmoteDefs}` (created) & `{BestiaryDefs,NetDefs,Types}` (modified)
  - `ServerStorage.Data.Monetization.{Products,Passes}` (modified)
  - `ServerScriptService.LegacyCharacterFix` (created) & `ServerScriptService.Server.Services.{DataService,PartyService,MonetizationService,HubLobbyService}` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (modified)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{AssetPreloadController,LobbyPlayerController,LobbyPromptController}` (created) & `{HubLobbyController,CurrencyController,NotificationController,SettingsController,LobbyAtmosphereController,MainMenuController,MatchmakingController}` (modified)
  - `StarterGui.PixelLobby_Settings` (created) & `StarterGui.PixelLobby_{TopBar,Items,Emotes,Notification}` (modified)
  - `Workspace.LobbyMap` (`MasterDispatchBoard`, `DepotEspressoMachine`, `BayHazardBeacon`s, `GuardBoothBeacon`, `BoomboxEqualizer`, `DepotTransformer`, double-sided `BayStatusSign`s, courtyard boards, 3D `Skull` bobbleheads, puddles, `GroundMistEmitters`) & `Lighting.LobbyHorrorGrade`
- **Repository Files Modified:**
  - `UI_PLACEHOLDERS.md`, `GAME_DESIGN.md`, `LESSONS.md`, `DEVLOG.md`
- **New Dependencies:**
  - C2S remotes `LobbyPlayerAction`, `LobbyFlashlightAim`; S2C remote `LobbyFX`.
  - `Clockwork_Acc_v1` profile fields `PreGameInventory`, `PreGameLoadout`, `EmotesOwned`, `EquippedEmote`; `TeleportData` fields `Difficulty`, `CrewLoadouts`.
  - Replicated `Player` attributes `FlashlightOn`, `FlashlightPitch`, `FlashlightYaw`, `ActiveEmote`, `ActiveEmoteSeq`, `EquippedEmote`, `EspressoBoostUntil`, `StagedGearCount`.
- **Next Steps / Known Issues:**
  - Wire `TeleportData.Difficulty` (`"HARDCORE"`) and `TeleportData.CrewLoadouts` consumption on arrival in `ShiftService` inside `The game part` (`placeId: 93445054108906`) when ready.
  - Commit open script Drafts in Studio's **Drafts** widget and **Save / Publish** `THE horror driving game`.

---

## 2026-11-23 — justhyne1205 (via Antigravity) (CreepyCrawlie 3D SFX, Happy-Unsettling Factory Theme & Zone Silence, Wrist PDA `[M]` Open/Close SFX)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - **1. CreepyCrawlie 3D Spatial Audio Suite (`StarterPlayer.StarterPlayerScripts.Client.Controllers.CreepyCrawlieController`):**
    - Attaches a `CrawlieSpatialAudio` folder to every live `CreepyCrawlie` rig's `MeshPart` (`CreepyCrawlie_Export_Mesh`), automatically skipping static authoring templates in `Workspace.MonsterModels` and `ReplicatedStorage.Assets.Monsters`:
      - `CrawlieSkitterLoop` (`rbxasset://sounds/action_footsteps_plastic.mp3`, `Looped = true`, `RollOffMinDistance = 6`, `RollOffMaxDistance = 54`, chitin EQ `-10 / +4.5 / +7.5` dB): dynamically scales `Volume` (`0.28..0.80`) and `PlaybackSpeed` (`2.15..3.10` + gait flutter) with live movement speed & `IsAttacking`, dropping cleanly to `0` when stationary or dead.
      - `CrawlieJawChitter` (`rbxassetid://9125802013`, `RollOffMaxDistance = 34`) & `CrawlieMandibleClick` (`rbxassetid://9118442066`, `RollOffMaxDistance = 32`): alternating proximity bursts inside `26` studs synced to `CurrentJawDeg > 2.0`, accelerating from `~1.6–2.6s` far away to rapid `0.42–0.77s` spasms up close.
      - `CrawlieLockHiss` (`rbxassetid://9119299641`, `RollOffMaxDistance = 46`, + `ReverbSoundEffect`): triggers on `hasTarget` rising edge within `42` studs (`6.5s` per-crawler cooldown).
    - Layered `CRUNCH_CRACK_ID` (`rbxassetid://9126169439`) onto stomp `Squish`, and replaced the two broken legacy sound IDs (`rbxassetid://9114221895`) on `VengeanceShriek` and `PullApart`/`LegsUpDevour` with verified `LOCK_HISS_ID` + `JAW_CHITTER_ID` / `CRUNCH_CRACK_ID` layers.
  - **2. Happy-But-Unsettling Factory Theme + Complete Outdoor/Rain Silence + Monster Chase Cut-Out:**
    - **Custom Synthesized Seamless `.wav` Loop (`Assets/audio/FactoryTheme_HappyUnsettling.wav`, untracked local asset):** Generated an original `32.0s` (`16`-bar, `120 BPM`, 44.1 kHz 16-bit stereo PCM) retro corporate Farfisa lounge organ + walking upright bass + whistling lead + detuned haunted celesta music-box chime + vinyl dust & periodic analog reel-to-reel tape wow/sag track ready for optional Studio upload (`CUSTOM_FACTORY_THEME_ID` / `SoundService.CustomFactoryTheme`).
    - **Live In-Game Factory PA Theme & Zone Mixer (`AudioController`, `RainController`, `VanImmersionController`, `ShiftService`):**
      - Dynamically resolves `Main_Floor_Slab` inside `Workspace.Factory` (`PointToObjectSpace`) so `InFactoryZone` stays accurate across `MapService` shift relocations without hardcoded coordinates, publishing `LocalPlayer:SetAttribute("InFactoryZone", isInFactory)`.
      - Plays `FactoryTheme` (`rbxassetid://1840233094`, overhead PA horn `EqualizerSoundEffect` + warehouse `ReverbSoundEffect` + subtle `DistortionSoundEffect` + organic reel-to-reel pitch warble & periodic tape sag) layered with `FactoryUndertone` (`rbxassetid://1835966604`, faint detuned carousel undertone) inside the Factory while driving **all other ambience/music** (`EerieTrackA/B`, `AmbientDrone`, `EerieWind`, random stingers, distant thunder, `RainController` drizzle/storm/interior loops, `VanImmersionController` tin-roof rain patter, and legacy `DepotPASpeaker` loops) smoothly to `0`.
      - **Monster Chase Cut-Out:** Detects any monster threat (`threat >= 0.34`, including live `CreepyCrawlie` spawns in `Workspace.CreepyCrawlieSwarm`) and performs a fast tape-drop cut-out (`rate = 9.5`, pitch-sagging `-0.18`) on `FactoryTheme`/`FactoryUndertone` so `TensionMusic` + `PanicDrone` take over immediately, then smoothly fades the cheerful PA theme back in once danger clears.
  - **3. Wrist Menu (`[M]`) Retro-CRT Open & Close Sound Suite (`WristMenuController`):**
    - Built `SoundService.WristMenuAudio` with Master Volume (`_WristBaseVol`) preservation and async preloading:
      - **`Open()`:** Stage 1 (`t = 0.00s` horizontal phosphor snap) fires crisp mechanical housing click (`WristLatchClick`, `rbxassetid://10066968815`) + retro telemetry carrier beep (`WristBootCarrier`, `rbxassetid://9117060349`) + `WristBootChirp`; Stage 2 (`t = 0.12s` vertical CRT unfold) fires ascending computer readout blip (`WristUnfoldBlip`, `rbxassetid://9125389685`) + high harmonic ping.
      - **`Close()`:** Plays analog CRT phosphor collapse (`WristCloseCollapse`, pitch-tweening `1.14 → 0.66` over `0.16s` while fading out) + lower-pitched latch shutoff click (`0.74x`).
    - Also fixed 4 pre-existing `player` → `localPlayer` nil-index bug references around `DevControlledMonster` in `WristMenuController.buildGui`.
- **Verified (`Play Solo` on `The game part`):**
  - Confirmed 100% of new `Sound` instances report `IsLoaded == true` and `TimeLength > 0` with **`0` console errors or failed sound loads**.
  - Verified Factory spawn (`InFactoryZone = true`: `FactoryTheme.Vol = 0.3400`, `FactoryUndertone.Vol = 0.0520`, all outdoor horror & rain loops `0.0000`), stepping outside (`Z = 180`: `FactoryTheme.Vol → 0.0002`, outdoor horror & rain fade in), re-entering Factory (`FactoryTheme.Vol → 0.3398`, outdoor & rain silence), Cmdr `creepycrawlie spawn` inside Factory (`CrawlieSkitterLoop` + `CrawlieLockHiss` + `CrawlieJawChitter` active, `FactoryTheme.Vol → 0.0000`, `TensionMusic.Vol → 0.2767`, then `creepycrawlie clear` restores `FactoryTheme.Vol → 0.3381`), and live `[M]` open/close telemetry. Returned Studio cleanly to `Edit` mode.
- **Studio Paths Modified (`The game part`):**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.CreepyCrawlieController`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.AudioController`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.RainController`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanImmersionController`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController`
  - `ServerScriptService.Server.Services.ShiftService`
- **Repository Files Modified:**
  - `DEVLOG.md`
- **New Dependencies:**
  - Player Attribute: `InFactoryZone` (`boolean`, client-side published by `AudioController`).
  - Runtime SoundService Folders: `SoundService.WristMenuAudio`; `CrawlieSpatialAudio` on live `CreepyCrawlie` `MeshPart`s.
- **Next Steps / Known Issues:**
  - Optional: Upload `Assets/audio/FactoryTheme_HappyUnsettling.wav` in Studio Asset Manager and paste its `rbxassetid://...` into `CUSTOM_FACTORY_THEME_ID` at the top of `AudioController` (or into a `Sound` named `SoundService.CustomFactoryTheme`).
  - Commit open script Drafts (`CreepyCrawlieController`, `AudioController`, `RainController`, `VanImmersionController`, `WristMenuController`, `ShiftService`) in Studio's **Drafts** widget and **Save / Publish** `The game part`.

---

## 2026-11-23 — justhyne1205 (via Antigravity) (Personal Upgrade Menu SFX)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - Added Master-Volume-aware (`_WristBaseVol` / `SettingMasterVolume`) feedback sound effects to `StarterPlayer.StarterPlayerScripts.Client.Controllers.PersonalUpgradeController`:
    - Built and preloaded `SoundService.PersonalUpgradeAudio` on startup via `ensureAudioRig()` containing 5 verified SFX: `PersonalUpgOpen` (`rbxassetid://9117060349`), `PersonalUpgClose` (`rbxassetid://10066968815`), `PersonalUpgConfirmChime` (`rbxassetid://9118046636`), `PersonalUpgConfirmBlip` (`rbxassetid://9125389685`), and `PersonalUpgDeny` (`rbxassetid://9119713951`).
    - Plays a clean boot chirp on `OpenShop("PersonalUpgrades")`, a lower mechanical latch close click when closing via `DoneBtn` or `Escape` (guarded by `gui.Enabled`), a pitch-ascending tier-scaled (`1/2/3`) two-tone confirmation chime + harmonic UI blip on successful Health/Speed training upgrades, and a low deny tone if a purchase is rejected or fails.
- **Verified (`Play Solo` on `The game part`):**
  - Confirmed all 5 `SoundService.PersonalUpgradeAudio` sounds preload (`IsLoaded == true`, `TimeLength > 0`) with zero sound load failures.
  - Verified live UI flows: `OpenShop("PersonalUpgrades")` (`PersonalUpgOpen`), out-of-range `BuyBtn` click (`PersonalUpgDeny`), `DoneBtn` close (`PersonalUpgClose`), and terminal-range Health Tier 1 upgrade purchase (`PersonalUpgConfirmChime` + `PersonalUpgConfirmBlip` `+0.07s`, `StatusLabel = >> UPGRADE PURCHASED!`). Returned Studio cleanly to `Edit` mode.
- **Studio Paths Modified (`The game part`):**
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.PersonalUpgradeController`
- **Repository Files Modified:**
  - `DEVLOG.md`
- **New Dependencies:**
  - Runtime SoundService Folder: `SoundService.PersonalUpgradeAudio`.
- **Next Steps / Known Issues:**
  - Commit open script Draft (`PersonalUpgradeController`, alongside prior pending script Drafts) in Studio's **Drafts** widget and **Save / Publish** `The game part`.


---

## 2026-11-23 — justhyne1205 (via Antigravity) (Extended-Range Rain Overhaul, Layered Puddles & Dual-Wave Ripples, Wrist Menu `RAIN QUALITY` Toggle)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - **1. Rain Visuals Overhaul (`StarterPlayer.StarterPlayerScripts.Client.Controllers.RainController`):**
    - **13-Curtain 3-Ring Extended Sky Rain + Dual-Scale Silver Streaks:** Raised sky cloud decks (`46 / 56 / 66` studs) and added a 5-part `Horizon` ring (`RainHorizonFront`, `RainHorizonDeepFwd` extending `114+` studs ahead along camera/van heading, `RainHorizonLeft/Right/Back` — `HIGH` only) plus secondary `HeavySilverDrops` emitters (`HIGH` only) on all 8 Near & Far curtains for dense silver sheets in headlights and streetlamps.
    - **Moody Wet-Road Mist & Raycast-Snapped Crown Splashes:** Enabled `RainStormMist` and `LowAsphaltSpray` (`88×2.2×88`) during all outdoor rain (`HIGH` only) and raycast-snapped `RainGroundSplash` (near) + `FarGroundSplash` (`HIGH` only, `78×0.25×78`) to live open-sky ground height every `0.10s`.
    - **DeliveryVan Rain Bounce & Tire Spray (Anchored under `CurrentCamera.RainSystem` — Moving Van Physics Rule safe):** Added `VanHoodBounceSplash`, `VanRoofBounceSplash` (`HIGH` only), speed-scaled rear-tire `VanTireSprayL` / `VanTireSprayR` (`HIGH` only above `12` studs/s), and `VanPuddlePloughSplash` burst emissions when wheels drive through puddles.
    - **Layered Puddles & Dual-Wave Ripples:** Expanded `GroundPuddles` to `54` (`14–24s` life, `6–92` stud spread on `HIGH`, batched `workspace:BulkMoveTo` updates), adding a darkened asphalt `WetRim` underneath each `Glass` puddle core and upgrading the `192×192` `SurfaceGui` to `3` paired concentric ripple waves (`OuterRing` + trailing `InnerRing` + impact center `ImpactDot` flash). Upgraded `GroundRipples` to `68` surface-normal-aligned dual-wave expanding rings.
    - **`HIGH` / `LOW` Quality Scaling (Lighting Untouched):** Preserved existing sky/lighting untouched. On `LOW` (`SettingRainHighQuality == false`), disables `Horizon` sky sheets, `HeavySilverDrops`, `RainStormMist`, `LowAsphaltSpray`, `FarGroundSplash`, `VanRoofBounceSplash`, `VanTireSprayL/R`, and window `WakeBead3D` trails while keeping light Near/Far sky rain (`35%` rate), `OnFootCloseRain`, audible rain loops (`DrizzleLoop`, etc.), reduced puddles (`10–16`, single active ripple slot), reduced ground ripples (`<= 22`), `VanHoodBounceSplash`, lens droplets (`5–12`), and 3D `VanWindowDrops3D` beads (`45%` cap, `55%` rate).
    - Also fixed `VanImmersionController:632` (`localPlayer` → `player`) so cab tin-roof audio checks run error-free.
  - **2. Persistent `RAIN QUALITY` (`HIGH` / `LOW`) Toggle (`StarterGui.PixelGame_WristPDA`, `WristMenuController`, `DataService`):**
    - Added `Row_RainQuality` (`LayoutOrder = 5`, `"RAIN QUALITY"`, `ToggleBtn`) to `StarterGui.PixelGame_WristPDA.BottomRightDock.Body.Page_Settings` (`Row_MasterVolume = 6`, `Row_ReplayTutorial = 7`), wired into `WristMenuController` (`refreshSettingsTab`, live toggle + `SettingRainHighQuality` listener) and saved persistently in `DataService` (`ACCOUNT_TEMPLATE.Settings.RainHighQuality = true`).
- **Verified (`Play Solo` on `The game part`):**
  - **Outdoors (`HIGH`, default):** Confirmed `QualityMode = "HIGH"`, `HorizonEnabled = true`, all `13` curtains + `HeavySilverDrops` active (`RainHorizonDeepFwd` at `Z=6`), `ActivePuddles = 27–38` (each with `WetRim`), `ActiveRipples = 20–21`, `DrizzleLoop.Volume = 0.5800`, `VanHoodBounceSplash` (`En=true, Rate=95`), `VanRoofBounceSplash` (`En=true, Rate=85`), and seated 1st-person `VanWindowDrops3D` (`VanWindowBeads = 140`, `WakeBeads = 78`).
  - **Wrist Menu Toggle (`HIGH` ↔ `LOW`) + Seated `LOW` Check:** Toggled `Row_RainQuality.ToggleBtn` via `[M] → SETTINGS`: confirmed `SettingRainHighQuality = false`, button `"LOW"`, `HorizonEnabled = false`, mist/far splashes off, light sky rain (`115`/`141`) + audio (`0.5800`) intact, puddles smoothly trimmed `27 → 10`, and seated 1st-person 3D window beads stayed active (`VanWindowBeads = 63`, `WakeBeads = 0`). Restored `"HIGH"` (`SettingRainHighQuality = true`), verified **`0` console errors**, and returned Studio cleanly to `Edit` mode.
- **Studio Paths Modified (`The game part`):**
  - `StarterGui.PixelGame_WristPDA.BottomRightDock.Body.Page_Settings` (`Row_RainQuality` added; `LayoutOrder` updated on `Row_MasterVolume` & `Row_ReplayTutorial`)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.RainController`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanImmersionController`
  - `ServerScriptService.Server.Services.DataService`
- **Repository Files Modified:**
  - `DEVLOG.md`
- **New Dependencies:**
  - Player Attribute & Setting: `SettingRainHighQuality` (`boolean`) / `DataService.ACCOUNT_TEMPLATE.Settings.RainHighQuality` (`boolean`, default `true`).
- **Next Steps / Known Issues:**
  - Commit open script Drafts (`RainController`, `WristMenuController`, `VanImmersionController`, `DataService`, alongside prior pending Drafts) in Studio's **Drafts** widget and **Save / Publish** `The game part`.

---

## 2026-11-23 — Antigravity (Riplatki)
- **Summary of Changes:** Resolved 13 gameplay, UI, camera, monster, and procedural map bugs in `"The game part"` (`placeId: 93445054108906`, Team Create v416):
  1. **Van 1st-Person Black Camera after Remote Van:** Guarded `StarterGui.Realism Mod.Realistic Head Movement` against `0/0` `NaN` (`dist <= 0.08`) and seated/drag/scriptable states, added `NaN` `Neck.C0` & `Camera.CFrame` healing in `VanController:setFirstPersonLock`, and ensured `stopRemoteVanCamera` always resets `CameraType = Custom` and `CameraSubject = Humanoid`.
  2. **Danger Music Playing Continuously:** Filtered `AudioController` `CreepyCrawlie` scanning to ignore `WorldModel`/`ViewportFrame` clones and removed the global `crawlieActive` `0.65` threat fallback so tension music stays `0` in Prep/safe zones unless a live threat is nearby.
  3. **Pilot Monster Button & Real Models:** Restyled `WristMenuController`'s `PilotMonsterBtn` from grey `"Outline"` to bright `"Primary"` amber (and `"Danger"` when active), closed PDA on possess, added terrain-aware camera scaling, and replaced `WristService.buildDevMonsterPuppet`'s 6-part black block dummy with cloned real monster models from `ReplicatedStorage.Assets.Monsters`.
  4. **2 Empty Alert Frames:** Fixed `CargoMonsterController` hiding `alertLabel`/`defendBanner` instead of `alertFrame`/`defendFrame` (`CargoLatchAlert` & `DefendCargoPrompt` in `PixelGame_MonsterAlerts`).
  5. **Unbreakable Bridges:** Added `"bridge"`, `"river"`, `"culvert"`, `"pier"`, `"fuelbay"` protection to `VanController` and `VanDamageService.tryRamTarget` so `CoveredBridgeLandmark` and `Road_Bridge` can never be rammed/broken.
  6. **Stop Driving Out of Gas:** Zeroed throttle, boost, crawl-assist, and max speed (`0`) in both `VanController` and `VanDrive` Remote Van physics when `VanFuel <= 0` (respecting `VanCoastUntil` momentum).
  7. **Factory Interior Grass:** Added `ProceduralRoadGraph:IsCellReservedForDepot`, filtered `MapService` forest border spawning/despawning against depot lots & `IsPositionInFactory`, and lowered `DepotGroundPad` below `Bay_Floor_Apron` / `Main_Floor_Slab`.
  8. **Continuous Bridge Water & Prop Exclusion:** Added `ChunkBuilder` `BridgeRiverExtension` carving across adjacent forest parcels so rivers flow continuously instead of ending at chunk edges, and added bridge river corridors to `isClear()` so trees, mounds, rocks, and dead grass never spawn on water.
  9. **Door Monster Seat-Switch Crawl-Over:** Allowed `[C]` seat-switching out of `DriverSeat` during `DoorMonster` `Approach`/`Threat` in `VanDrive`, and added a full `CrawlingCab` state in `DoorMonster` & `DoorMonsterController` where the Door-Ripper flings the driver door open, crawls over `DriverSeat` toward `FrontPassengerSeat`, and can be kicked back with `[E]` or rips the passenger out into the forest drag.
  10. **Fuel Bay Platform Requirement:** Built `Workspace.StartArea.DepotFuelPump.FuelBayPlatform` (`FuelDockingZone` + `RunwayLEDs`) in Edit mode, plus procedural `FuelBayPlatform`s on roadside `GasPump`s in `ChunkBuilder.BindFuelPump`, requiring `DeliveryVan` to be parked on the platform to refuel.
  11. **Visible Edit-Mode Leaderboards:** Built `Workspace.StartArea.EmployeeLeaderboardBoard` and `ShiftContractsBoard` in Edit mode at `Z = 362` (in front of `ConveyorBelt` at `Z = 374`) and updated `MapService.createWarehouseBoards` & `RefreshContractsBoard`.
  12. **Smooth Elevation Transitions:** Thickened `ChunkBuilder` `GrassGround` slabs (`14` studs deep), aligned tree/landmark/prop heights with `slabYOffset`, and added `ElevationSlopeWedge` (`WedgePart`) ramps along all higher neighboring chunk borders.
- **Verification:** `loadstring` passed across all 13 modified scripts (`0` syntax errors); Play Solo verified `0` game script errors, `NaN`-free `Neck.C0`/`Camera.CFrame`, `TensionMusicVol = 0.000` in Prep, hidden `CargoLatchAlert`/`DefendCargoPrompt`, `RemoteVan = true`, `riverExts = 20`, `wedges = 227`, and `depotOverlap = 0` on `ReserveAndRelocateDepot(8)`.
- **Studio Paths Modified/Created:** `StarterGui.Realism Mod.Realistic Head Movement`, `VanController`, `AudioController`, `CargoMonsterController`, `WristService`, `WristMenuController`, `VanDamageService`, `Workspace.DeliveryVan.VanDrive`, `DoorMonster`, `DoorMonsterController`, `ProceduralRoadGraph`, `MapService`, `ChunkBuilder`, `Workspace.StartArea.DepotFuelPump.FuelBayPlatform`, `Workspace.StartArea.EmployeeLeaderboardBoard`, `Workspace.StartArea.ShiftContractsBoard`.

## 2026-11-23 — Antigravity (Riplatki) — Follow-Up Fixes
- **Summary of Changes:**
  1. **Road Grass Patch Fix (`ChunkBuilder.BuildRoadChunk`):** Updated road & bridge `GrassGround` slab CFrame Y offsets (`GROUND_TOP_Y - 7.0` / `GROUND_TOP_Y - 11.7`) to match the `14`-stud slab thickness so grass no longer rises 6.5 studs above roads (`RoadsChecked=26, BadRoadSlabs=0` verified in Play Solo).
  2. **Pilot / Morph Into Monsters Overhaul (`WristMenuController` & `WristService`):**
     - Switched pilot camera to `Enum.CameraType.Scriptable` with smooth mouse-look orbit (`LockCenter` when PDA is closed) and clean `CameraType = Custom` / `CameraSubject = Humanoid` restore on release (eliminating camera fighting/jitter).
     - Added procedural rig animation (`BulkMoveTo` across bone sub-models: stride leg/arm swing, body bob, jaw snap, wing flap, wheel spin, lunge attack, and `[Q]` roar) replicated via `PilotMoveSpeed`, `PilotAttackSeq`, and `PilotRoarSeq` attributes for all players.
     - Wired `E` / `LMB` (`Attack`) in `WristService` to execute each monster's **actual** attack/finisher via `Cmdr.Dispatcher:EvaluateAndRun` (Chaser finishers/devour, Window attack, Door Ripper threat/rip, Cargo breach, Gremlin windshield, Stare strike, Porch ambush, CreepyCrawlie swarm, Fog strike, Forest Hunter charge, Phantom Semi ram, Hitchhiker attack).
  3. **Far-From-Van Forest Hunter Enforcement (`ForestHunter`):** Added `FarFromVanWarnDist = 200`, `FarFromVanAttackDist = 240`, and `FarFromVanReturnDist = 175` so players who wander too far from `DeliveryVan` on foot (even along the road) get warned and then hunted/herded back toward the van by the Forest Hunter instead of walking off the end of generated chunks.
- **Studio Paths Modified:** `ServerStorage.Modules.ChunkBuilder`, `ServerScriptService.Server.Services.WristService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController`, `ServerStorage.Modules.Monsters.ForestHunter`.

## 2026-11-23 — Antigravity (Riplatki) — Monster Morph/Pilot Rig, IK & Immunity Fix
- **Summary of Changes:** Fixed all 3 Dev Monster Morph/Pilot issues in `"The game part"` (`placeId: 93445054108906`, Team Create v421):
  1. **Zero Lag / Detached Limbs (`WristService` & `WristMenuController`):** Stopped calling `Model:PivotTo()` on the server during `UpdatePose` (which replicated all 154+ visual parts back to clients and fought client `BulkMoveTo`), preserved template `PrimaryPart` + `HipHeight` (`PilotBaseHeightOffset`) on cloned puppets, synced pose via `PrimaryPart.CFrame` + `PilotPoseCF` attribute at `0.14s` intervals (preventing `AntiExploit` rate-limit warnings), and replaced flat bone offsets with a topologically ordered hierarchical bone tree (`Torso → Head → Jaw`, `Torso → UpperArm → Forearm → Hand → Fingers`, `Root → UpperLeg → LowerLeg → Foot`).
  2. **Pilot Self-Damage / Self-Kill Immunity (`WristService`, `ChaseMonster`, `ForestHunter`, `CreepyCrawlieMonster`):** Added an invisible `DevPilotImmunity` `ForceField` to the pilot's character while possessing a monster (removed on release), and skipped players with `DevControlledMonster ~= ""` in `ChaseMonster`, `ForestHunter`, and `CreepyCrawlieMonster` target selection and kill/damage handlers so triggering real attacks never kills the pilot.
  3. **Authentic Colossal Chaser Procedural Animation (`WristMenuController`):** Wired `Monster6_Skinwalker`'s actual 2-bone analytical arm IK crawling gait (`ARM_L1 = 42`, `ARM_L2 = 46`, alternating ground-hauling reaches, overhead palm-slam attack, wide-arm roar), Verlet dragging broken hind legs (`LEG_L1 = 15`, `LEG_L2 = 14.5`, `LEG_L3 = 11.5`), hunched torso heave/roll, and 85° unhinging jaw directly into `animatePilotPuppet` (with `camBack = 66` and colossal crawl speed). Also replaced a broken roar/attack sound ID (`9114221580`) with `rbxasset://sounds/action_jump_land.mp3`.
- **Verification:** `loadstring` passed across all 5 modified scripts (`0` syntax errors); Play Solo verified possessing `"Colossal Chaser"` (`Parts=154, Colossal=true, HipOff=8.2, FF=true, CamDuring=Scriptable`), moving + attacking (`HP=125->125`, zero self-damage, all parts within IK envelope), and releasing (`CamAfter=Custom, FFAfter=false, PuppetAfter=false`).
- **Studio Paths Modified:** `ServerScriptService.Server.Services.WristService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController`, `ServerStorage.Modules.Monsters.ChaseMonster`, `ServerStorage.Modules.Monsters.ForestHunter`, `ServerStorage.Modules.Monsters.CreepyCrawlieMonster`.

## 2026-11-24 — justhyne1205 (via Antigravity) (Blender PBR Remodel & Studio Integration: Employee Leaderboard & Shift Contracts Boards)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - Replaced both old blocky factory boards (`Workspace.StartArea.EmployeeLeaderboardBoard` and `Workspace.StartArea.ShiftContractsBoard`) with the newly remodeled, custom-textured Blender 5.3.0 PBR industrial kiosk models (`EmployeeLeaderboardBoard.glb` & `ShiftContractsBoard.glb`, `1024×1024` 4-map PBR atlas `rbxassetid://76582873551643`):
    - **Exact Placement & Floor Contact:** Rigidly aligned both imported models to the exact original board centers (`X = -10.00, Z = 362.00` and `X = -68.00, Z = 362.00`, facing `-Z` into the factory) and flush floor height (`minY = 1.911`), with `0` unanchored parts and all stray `Workspace.Scene` import wrappers removed.
    - **Live `BoardDisplay` SurfaceGui Preserved:** Transferred each board's existing `BoardDisplay` `SurfaceGui` (`BodyText` `TextLabel` + header) directly onto the recessed dark-glass screen mesh (`EmployeeLeaderboard_Screen_Mesh` `14×9` and `ShiftContracts_Screen_Mesh` `13×9`, `Face = Enum.NormalId.Front`, `LightInfluence = 0.15`), keeping 100% compatibility with `MapService` live leaderboard & contract updates without any script changes.
    - **Emissives & Visor Lighting:** Stripped `SurfaceAppearance` from `*_Emissive_Amber/Green/Red/Cyan_Mesh` sub-meshes and styled them as `Enum.Material.Neon` with industrial amber/green/red/cyan accents (visor brow LED strip, stack light, console status LEDs, rear disconnect indicator), plus an anchored invisible `VisorLightAnchor` `PointLight` (`Color = (255, 198, 108)`, `Range = 24`, `Brightness = 1.15`) tucked under each visor.
- **Verified (`Edit` Mode Visual Capture & `Play Solo` on `The game part`):**
  - Captured and inspected front and rear Edit-mode views of both kiosks: confirmed crisp readable screen headers/body text right-side-up, glowing Neon accents, bolted baseplates flush on the floor (`minY = 1.911`), detailed rear exhaust fans/louvers/service doors/conduits, and clean walking clearance from the conveyor line.
  - Verified in **Play Solo**: `empCount = 1`, `conCount = 1`, `unanchored = 0`, `MapService` live-populated both `EmployeeLeaderboardBoard` (`HIGHEST SHIFT REACHED` / `MOST CREDITS EARNED`) and `ShiftContractsBoard` (`3` active shift contracts) with `0` console errors, and returned Studio cleanly to `Edit` mode.
- **Studio Paths Modified (`The game part`):**
  - `Workspace.StartArea.EmployeeLeaderboardBoard` (replaced with PBR kiosk model)
  - `Workspace.StartArea.ShiftContractsBoard` (replaced with PBR kiosk model)
- **Repository Files Modified:**
  - `DEVLOG.md`
- **Next Steps / Known Issues:**
  - **Save / Publish** `The game part` in Roblox Studio to persist the replaced leaderboard and shift contracts models.

---

## 2026-11-24 — justhyne1205 (via Antigravity) (Fix: Creepy Crawlies Getting Stuck & Oscillating on Walls)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - Fixed AI Creepy Crawlies getting stuck on vertical walls and vibrating/oscillating wildly at wall-floor seams and corners in `ServerStorage.Modules.Monsters.CreepyCrawlieMonster`:
    - **Separated Physics Normal vs. Visual Normal:** Kept `c.Normal` snapped immediately to the true surface normal on every surface transition (eliminating the wall-vs-floor raycast ping-pong where `c.Pos` jumped to the new surface while `c.Normal` only partially lerped) and added a smoothly exponentially interpolated `c.VisualNormal` solely for `buildCrawlieCFrame`. Reduced `RAY_DIST_WALL` (`2.6 → 1.5`).
    - **Clean Wall Detach, Outward Hop & Reattach Cooldown:** Added `detachFromWall()` (pushes `c.Pos` `1.25` studs off the wall face, launches cleanly outward with `AirVelXZ` + `VelY`, sets `WALL_DETACH_COOLDOWN = 1.25s`, and deflects wall grazes while falling so crawlers land cleanly on walkable floors `Normal.Y >= 0.55`). Triggers automatically when the target is off the wall in open space (`outwardDot > 0.22`), when pouncing from above, when exceeding `MAX_WALL_STUCK_TIME = 1.15s`, on rapid corner flips (`RapidSwitchCount >= 3`), or via a `0.55s` net-displacement anti-stuck watchdog.
    - **Smart Wall Navigation & Ground Wall-Sliding:** On vertical walls, aims upward & sideways when the target is *behind* the wall (to crest over or wrap around obstacles) and downward toward floor level otherwise (eliminating chest-height `Y ≈ tPos.Y` directional jitter). On the ground during wall cooldown, slides tangentially along walls around building corners instead of re-sticking.
- **Verified (`Play Solo` on `The game part`):**
  - Passed `loadstring` syntax check (`true OK`) and verified all 4 live `Play Solo` stress scenarios with `0` console errors:
    - Chest-height vertical wall (`minD = 3.0`, `flips = 1`),
    - 90° wall-to-wall + floor inside corner (`minD = 3.0`, `flips = 1`),
    - High vertical wall `+13` studs (`minD = 3.0`, `flips = 1`),
    - Flush-to-floor `9`-stud barrier between crawler and player (`minD = 3.0`, `flips = 2`).
  - Returned Studio cleanly to `Edit` mode.
- **Studio Paths Modified (`The game part`):**
  - `ServerStorage.Modules.Monsters.CreepyCrawlieMonster`
- **Repository Files Modified:**
  - `DEVLOG.md`
- **Next Steps / Known Issues:**
  - Commit open script Draft (`CreepyCrawlieMonster`, alongside prior pending Drafts) in Studio's **Drafts** widget and **Save / Publish** `The game part`.

---

## 2026-11-24 — justhyne1205 (via Antigravity) (Fix: Procedural Map Floor Gaps Leading to the Void)
- **Summary of Changes (`The game part`, `placeId: 93445054108906`):**
  - Fixed procedural map floor voids appearing beside roads around the starting factory (`(-1, 0)` / `(1, 0)`) and around Shift 2+ relocated depots (`510×510`–`600×600` stud excluded holes around the `290×350` `DepotGroundPad`) across `MapService`, `ChunkBuilder`, and `ProceduralRoadGraph`:
    - **Always Spawn Solid Ground Slabs (`MapService.addForestBorderAround`, `ChunkBuilder.BuildForestChunk`):** Removed the cell-level exclusion of `IsCellReservedForDepot` and `IsPositionInFactory(wp, 58)` from forest chunk spawning so every non-road cell (`gz >= 0`) always spawns its solid `100×14×100` `GrassGround` slab.
    - **Zero Grass/Trees Inside Factory (`ChunkBuilder`, `ProceduralRoadGraph`):** Tightened `ProceduralRoadGraph:IsCellReservedForDepot` padding (`+55 → +8`), kept a flat `1`-cell elevation collar around depot lots and `gz <= 0`, seated slabs strictly under the factory footprint `0.15` studs lower (`Y = 0.71`, cleanly beneath `Bay_Floor_Apron` `1.11` and `Main_Floor_Slab` `1.91`), suppressed `RollingHillMound` / `ElevationSlopeWedge` / river carving near depots, and passed `MapService:IsPositionInFactory` into `ChunkBuilder.BuildForestChunk`'s `isClear()` check so zero trees or props clip into the factory.
    - **Multi-Tracker Streaming & Outer South Edge Safety (`MapService`, `ChunkBuilder`):** Boosted `MAX_SPAWNS_PER_TICK` (`14 → 24`), updated streaming distance checks (`minDistToTrackers`) to track both `DeliveryVan` and all live players' characters on foot, preserved `StartAreaGround` across depot relocations, rebuilt overlapping forest chunks cleanly as flat ground slabs on `ReserveAndRelocateDepot` (`updateStreaming(220)`), and sealed exposed south edges of `gz == 0` forest chunks outside `StartAreaGround`'s `X` span (`[-310..270]`).
- **Verified (`Play Solo` on `The game part`):**
  - Passed `loadstring` syntax checks on all 3 scripts (`true OK`).
  - **Live Shift 1 Audit:** Confirmed `Forest_-1_0 = true`, `Forest_1_0 = true`, `missingWithin700 = 0`, `voidWithin700 = 0`.
  - **Shift 2 Relocated Depot Sweep (`529` dense 25-stud raycast samples over `560×560` studs):** Confirmed `voidSamples = 0`, `grassAboveApronInFactory = 0`, `propsInsideFactory = 0`, and `0` console errors. Returned Studio cleanly to `Edit` mode.
- **Studio Paths Modified (`The game part`):**
  - `ServerStorage.Modules.ProceduralRoadGraph`
  - `ServerStorage.Modules.ChunkBuilder`
  - `ServerScriptService.Server.Services.MapService`
- **Repository Files Modified:**
  - `DEVLOG.md`
- **Next Steps / Known Issues:**
  - Commit open script Drafts (`ProceduralRoadGraph`, `ChunkBuilder`, `MapService`, alongside prior pending Drafts) in Studio's **Drafts** widget and **Save / Publish** `The game part`.

---

## 2026-11-24 — Antigravity (Fix: Getting Trapped Inside `DepartureVan` Cab on Exit in Lobby)
- **Root Cause (`THE horror driving game`, `placeId: 124598324996118`):**
  - Destroying `SeatWeld` on `DepartureVan`'s anchored `DriverSeat` and setting `hrp.CFrame` in the same server frame inside `HubLobbyService.removePlayerFromBay` immediately returned network ownership of the unanchored `HumanoidRootPart` to the Client, whose physics step resumed from its pre-handoff cab `CFrame` (`(-43.79, 7.63, 46.50)`) inside the sealed cab collision box. Jumping out with Spacebar also waited up to `0.7s–0.9s` before server polling noticed `hum.SeatPart ~= m.Seat`.
- **Summary of Changes:**
  - **`ServerScriptService.Server.Services.HubLobbyService` (`removePlayerFromBay`, `Start`):**
    - Cleaned up `SeatWeld` on both `hum.SeatPart` and `removedMember.Seat`, called `AntiExploitService:ExemptMovement(2.5)` + `NotifyTeleport`, pivoted `char:PivotTo(exitCF)` with zeroed linear/angular velocity plus a `0.12s` post-handoff server check, and sent `ExitCFrame = exitCF` on `BayState` (`InBay = false`).
    - Tightened unseated-member detection in the `Heartbeat` poll (`0.7s -> 0.35s`) and added a sealed-cab safety-net escape check rescuing any unseated player trapped inside `Bay_01..Bay_03` cabs (`|X| < 5.2, 3.2 < Y < 11.8, -11.2 < Z < -3.6` relative to bay van pivot).
  - **`StarterPlayer.StarterPlayerScripts.Client.Controllers.HubLobbyController`:**
    - Added `applyExitCFrame(exitCF)` to pivot the client cleanly onto `exitCF` across `Heartbeat` until `hum.SeatPart == nil` and outside the cab whenever `BayState` reports `InBay = false` with `ExitCFrame`.
    - Connected `UserInputService.JumpRequest` while seated in a bay (`cachedBay.InBay == true`) to immediately fire `BayAction("LeaveBay")`.
- **Verified (`Play Solo` on `THE horror driving game`):**
  - Passed `loadstring` syntax checks on both `HubLobbyService` and `HubLobbyController` (`"OK"`).
  - Reproduced with a non-default van skin (`EquippedVanPaint = "HazardYellow"` in memory) and Server-pivoted boarding into `Bay_01` `DriverSeat` (`(-43.79, 7.63, 46.50)`):
    - **`LeaveBay` button exit:** `Seat = nil`, `PixelLobby_BayHUD.Enabled = false`, `Pos = (-46, 3.00, 8)` (`0.20` studs from target exit at both `450ms` and `900ms`).
    - **Jump exit (`hum.Jump = true`):** `Seat = nil`, `PixelLobby_BayHUD.Enabled = false`, `Pos = (-46, 3.00, 8)` (`0.20` studs from target exit at `500ms`).
  - Console output showed **0 warnings and 0 errors** (`68/68` assets preloaded); Studio returned cleanly to `Edit` mode.
- **Studio Paths Modified (`THE horror driving game`):**
  - `ServerScriptService.Server.Services.HubLobbyService`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.HubLobbyController`
- **New Dependencies:**
  - `BayState` payload optional field `ExitCFrame: CFrame?`.
- **Repository Files Modified:**
  - `LESSONS.md`, `DEVLOG.md`
- **Next Steps / Known Issues:**
  - Commit open script Drafts (`HubLobbyService`, `HubLobbyController`) in Studio's **Drafts** widget and **Save / Publish** `THE horror driving game`.

---

## 2026-11-24 — Antigravity (Docs: Add `3D Modeling & Roblox Asset Standards (Horror)` Rules)
- **Summary of Changes:**
  - Appended `## 3D Modeling & Roblox Asset Standards (Horror)` cleanly after Section 2 in `GEMINI.md`, `CLAUDE.md`, and `README.md` (preserving all existing workflow rules, architecture guidelines, and attribution notes verbatim), covering Roblox scale/transform standards (`1 stud = 0.28m`, `1.65m` reference height, bottom-center origin, `-Z` forward), topology/polycount/FBX export rules (`< 8,000–10,000` tris, outside normals, Smart UV `0.02`, flat Principled BSDF materials, `FBX_SCALE_NONE`, no Leaf Bones), 4-phase Blockout-to-Detail `bmesh` scripting, and measurable asymmetry/reference-bounds horror geometry rules.
- **Studio Paths Modified/Created:**
  - None (repository instruction docs only).
- **Repository Files Modified:**
  - `GEMINI.md`, `CLAUDE.md`, `README.md`, `DEVLOG.md`
- **New Dependencies:**
  - None.
- **Next Steps / Known Issues:**
  - None.

---

## 2026-11-24 — Antigravity (Lobby 16-Bit Pixel CRT `SurfaceGui` & `BillboardGui` Overhaul)
- **Summary of Changes (`THE horror driving game`, `placeId: 124598324996118`):**
  - Reused the 59 Group-authorized pixel-art assets in `ReplicatedStorage.Assets.PixelUI.AssetCatalog` (`Frame_Modal_Amber/Green/Crimson`, `Frame_Card_Dark/Locked`, `Btn_Primary_Amber`, `Badge_Tag`, `Tile_DitherHeader_*`, `Tile_HazardStripe_*`, `Tile_CRTScanlines`, `Divider_Pixel`, `Pip_*`, `Icon_ParcelWireframe`, and 16×16 station icons) to upgrade every outdoor `SurfaceGui` and `BillboardGui` in `Workspace.LobbyMap` while preserving the existing dark-obsidian + amber/green/crimson aesthetic, `ZIndexBehavior = Sibling`, and `MaxDistance = 500` (leaving cab interior gauges/monitors untouched):
    - **7 Outdoor Marquees & Boards (`Shops`, `Borders`):** Upgraded `P.A.R.A.L.L.A.X. // NIGHT DISPATCH`, `VAN SKINS & GARAGE`, `PRE-GAME SUPPLY CAGE`, `CREW EMOTES LOUNGE`, `ROUTE 09 — SHIFT EXIT`, `MasterDispatchBoard.DispatchSurface`, and `DepotEspressoMachine.Marquee.SurfaceGui` with 9-slice pixel frames, header dither bands, hazard strips, pixel icons, `Badge_Tag`s, pixel dividers, and CRT scanlines.
    - **12 Departure Bay Signs (`Bay_01..Bay_06` Front & Back + `HubLobbyService`):** Added pixel bezels, `Icon_Van`/`Icon_Lock`/`Icon_Warning`, dynamic 4-pip `CrewPips` meters, and live `STANDARD` (`Amber`) ↔ `HARDCORE`/`LOCKED` (`Crimson`) ↔ `LAUNCHING` (`Green`) asset swapping in `HubLobbyService.updateBayVisuals`.
    - **Courtyard Boards (`DepotBoard_Leaderboard`, `DepotBoard_Dossier` + `HubLobbyService.mountBoardDisplay`):** Upgraded both Edit-mode previews and runtime server boards with `Frame_Modal_Amber`, `Frame_Card_Dark`, header icons, `TOP 05` / `12 FILES` tags, live green status footers, and CRT scanlines.
    - **Van Exterior Livery (`ShowcaseVan`, `Bay_01..Bay_03.DepartureVan`, `LobbyVanTemplate`):** Upgraded `Details.SignL.SurfaceGui` (`Frame_Modal_Amber` + `Icon_ParcelWireframe` + `Arcade`/`Code` typography) and `SlidingDoor.DoorPanel.SurfaceGui` (`Arcade` stencil + `UNIT 04` badge).
    - **BillboardGuis (`PixelStationMarker` + `LobbyPromptController`):** Added 4 distance-gated (`MaxDistance = 85`) `PixelStationMarker` `BillboardGui`s (`ESPRESSO +SPD`, `[H] TEST HORN`, `FIELD GUIDE`, `TOP COURIERS`) and upgraded `PixelLobbyPrompt_*` `BillboardGui`s with `Frame_Modal_Amber`, `Tile_DitherHeader_Amber`, `Divider_Pixel`, per-station `StationIcon`, CRT scanlines, and automatic `PixelStationMarker` hide-on-show.
- **Verified (`Edit` & `Play Solo` on `THE horror driving game`):**
  - Passed `loadstring` syntax checks on `HubLobbyService` and `LobbyPromptController` (`"OK"`).
  - Visual `screen_capture` inspection (`PixelSigns_Storefronts`, `PixelSigns_CourtyardBoards`, `PixelSigns_BaysFront`) confirmed crisp pixel frames, icons, pips, and text readability.
  - Play Solo confirmed `PixelLobbyPrompt_EspressoPrompt` renders with `StationIcon`/`Divider`/`Scanlines` while hiding `PixelStationMarker` (and restores `MarkerRestored = true` on exit), `Bay_01` `BayStatusGui` dynamically swaps `Amber` -> `Crimson` across `FrameImg`, `HeaderDither`, and `CrewPips.Pip_1` when toggling `SetDifficulty = "HARDCORE"`, and console output showed **0 warnings and 0 errors** (`68/68` assets preloaded). Studio returned cleanly to `Edit` mode.
- **Studio Paths Modified (`THE horror driving game`):**
  - `Workspace.LobbyMap.{Shops,Borders,DepartureBays,LotProps}` (`SurfaceGui`s + `PixelStationMarker` `BillboardGui`s)
  - `ReplicatedStorage.Assets.LobbyKit.LobbyVanTemplate.{Details.SignL,SlidingDoor.DoorPanel}.SurfaceGui`
  - `ServerScriptService.Server.Services.HubLobbyService`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.LobbyPromptController`
- **Repository Files Modified:**
  - `GAME_DESIGN.md`, `DEVLOG.md`
- **New Dependencies:**
  - `PixelStationMarker` `BillboardGui`s under interactive Lobby station parts; `HubLobbyService` now requires `ReplicatedStorage.Assets.PixelUI.AssetCatalog`.
- **Next Steps / Known Issues:**
  - Commit open script Drafts (`HubLobbyService`, `LobbyPromptController`) in Studio's **Drafts** widget and **Save / Publish** `THE horror driving game`.

## 2026-11-24 — Antigravity (Riplatki) — Client-Cloned Pilot Visuals & Gravity Grounding
- **Summary of Changes:** Fixed the remaining monster morph/pilot part-separation and floating bugs in `"The game part"` (`placeId: 93445054108906`):
  1. **Zero Part Separation Under `StreamingEnabled = true` (`WristService` & `WristMenuController`):** Replaced server-side cloning of full 154-part visual models with a **1-part `Persistent` invisible server anchor** (`DevMonster_<kind>` carrying `PilotAssetName`, `PilotPoseCF`, `PilotMoveSpeed`, `PilotAttackSeq`, `PilotRoarSeq`, `PilotModelHeight`, `PilotBaseHeightOffset`). Clients now clone the visual monster rig 100% locally from `ReplicatedStorage.Assets.Monsters[assetName]` into `workspace.ClientPilotMonsters` so all parts exist instantaneously on frame 0 in exact rest pose with zero streaming partial-loads or detached limbs, and auto-cleanup when the anchor is released.
  2. **Smooth Gravity Grounding (No More Stuck Floating) (`WristMenuController`):** Lowered ground-raycast origin from `+max(12, modelHeight)` (which hit the warehouse roof/beams!) to `+6` studs above root with `-500` stud downward reach (excluding `DevControlledMonsters`, `ClientPilotMonsters`, `DeliveryVan`, and character), and added smooth vertical gravity (`-95 studs/s²`) when `Space` is released so flying up always drops cleanly back to the floor.
- **Verification:** `loadstring` passed (`0` errors); Play Solo verified `AnchorParts=1, VisualParts=154, MaxDist=64.0, AnchorY=10.1 (FloorY=1.9 + HipHeight=8.2), HighRayY=1.9, AncAfter=false, VisAfter=false`, zero game errors and zero `AntiExploit` warnings.
- **Studio Paths Modified:** `ServerScriptService.Server.Services.WristService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController`.

## 2026-11-24 — Antigravity (Riplatki) — Phantom Semi Spider IK & Direct Morphed Pilot Attacks
- **Summary of Changes:** Fixed Phantom Semi pilot animations and replaced duplicate AI-spawning attacks with direct morphed-user attacks in `"The game part"` (`placeId: 93445054108906`):
  1. **Phantom Semi & Phantom Van Hexapod Spider-Arm IK (`WristMenuController`):** Detected `Hull + Leg_L1_U/R1_U` rigs and wired `PhantomSemiController`'s authentic analytical 2-bone spider-leg IK (`LEG_L1 = 9.2`, `LEG_L2 = 15.6`), alternating hexapod tripod gait (`{L1, R2, L3}` / `{R1, L2, R3}`), hull suspension bob/pitch/roll, crouch-to-lunge Attack ram, and front-leg threat flare on Roar.
  2. **Direct Morphed-Player Attacks — Zero Duplicate AI Spawns (`WristService` & `WristMenuController`):** Replaced `Cmdr.Dispatcher:EvaluateAndRun(...)` in `WristService` `DevMonsterControl("Attack")` with direct monster-specific strikes originating from the morphed player's own puppet (`Colossal Palm Slam`, `Spider-Semi Ram`, `Lunge Rip`, `Wing-Dive Swipe`, `Pounce Bite`, `Psychic Shockwave`) that damage/knockback other non-piloting players and slam `DeliveryVan` directly, replicate `PilotAttackStyle`/`PilotAttackPos` for client impact shockwave VFX, and throttle `UpdatePose` (`0.22s` + pause on `E`/`Q`/`X`) so `AntiExploit` `MinInterval` never drops pilot attacks.
- **Verification:** `loadstring` passed (`0` errors); Play Solo verified `Phantom Semi` client visual rig (`Anchor=true, Visual=true, LegMoved=0.80, DupAISpawned=false`), zero game errors.
- **Studio Paths Modified:** `ServerScriptService.Server.Services.WristService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController`.

## 2026-11-24 — Antigravity (Riplatki) — Creepy Crawlie Rig, Wall Collision, Jump, Van Standing & [R] Signature Specials
- **Summary of Changes:** Resolved all 4 remaining Dev Monster Morph / Pilot issues in `"The game part"` (`placeId: 93445054108906`):
  1. **Creepy Crawlie Skinned Mesh Fix (`WristMenuController`):** Preserved `Animator`/`AnimationController` on skinned rigs, included visible `PrimaryPart` meshes (`CreepyCrawlie_Export_Mesh`) in `bulkParts` so the mesh moves with `rootCF`, and tagged the cloned rig `"CreepyCrawlie"` via `CollectionService` so `CreepyCrawlieController` automatically drives its 8 skinned spider legs, head tracking, jaw opening, and spatial chittering SFX.
  2. **Wall Collision + Grounded Jump + Stand on Van (`WristMenuController`):** Removed `DeliveryVan` from the pilot ground raycast exclude list so monsters can stand and jump on top of the van; added horizontal wall/obstacle raycast collision with tangent wall-sliding (no more noclipping through walls/shelves/van sides); replaced continuous `Space`-to-fly floating with a real grounded jump impulse (`Space` jumps once when grounded, gravity `-105 studs/s²` always pulls you back down).
  3. **Monster-Specific `[R]` Signature Specials & Controls HUD (`WristService` & `WristMenuController`):** Added `[R]` (`DevMonsterControl("Special")`) executed directly by the morphed player (zero duplicate AI spawns) plus a bottom-center `DevPilotControlsHUD` bar showing each monster's exact `[E]` / `[R]` / `[Q]` / `[Space]` / `[X]` moves:
     - **Colossal Chaser:** `[R]` **Eat/Devour Van** (ejects crew, deals `35` van dmg, hides/swallows `DeliveryVan` for 5s) or **Throw Player** (`115` studs/s fling + `55` dmg + ragdoll).
     - **Phantom Semi / Ambient Traffic:** `[R]` **Aerial Spider Vault / Evade** (high acrobatic leap over van/hazards).
     - **Creepy Crawlie:** `[R]` **Rip In Half** (lethal execution with `ChaserRippedApart` split) or skitter lunge.
     - **Door Ripper:** `[R]` **Rip From Van** (yanks seated players straight out of `DeliveryVan` for `50` dmg).
     - **Forest Hunter:** `[R]` **Predator Charge**; **Stare Phantom / Fogwardens:** `[R]` **Shadow Blink**; **Cargo Monster:** `[R]` **Cargo Breach**; **Gremlin / Window / Porch / Hitchhiker:** `[R]` **Sabotage (-20% Fuel) / Ambush Pounce**.
- **Verification:** `loadstring` passed (`0` errors); Play Solo verified `Creepy Crawlie` (`Visual=true, Tagged=true, AnimCtrl=true, MeshDist=0.04, SpecStyle=DashCharge, SpecSeq=1`, `DevPilotControlsHUD` active), zero game errors.
- **Studio Paths Modified:** `ServerScriptService.Server.Services.WristService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController`.

## 2026-11-24 — Antigravity (Riplatki) — Creepy Crawlie 3D Wall & Surface Climbing
- **Summary of Changes:** Added full 3D surface climbing for the piloted **Creepy Crawlie** in `WristMenuController` (`"The game part"`, `placeId: 93445054108906`):
  - 3-ray surface climber: forward wall/van/pillar latch probe, inward surface adhesion ray, and edge wrap-over probe (so you can crawl up walls, across ceilings, and smoothly wrap over the sides of `DeliveryVan` onto its roof).
  - Camera-projected tangent movement (`W` climbs up when looking up a wall, `A`/`D` strafe along the surface), smooth 3D surface-normal body orientation (`CFrame.lookAt(pos, pos + lookOnSurf, devPilotSurfaceNormal)`), and wall-leap `[Space]` jump-off.
- **Verification:** `loadstring` syntax check passed (`SyntaxOK`), saved to Team Create.
- **Studio Paths Modified:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController`.

## 2026-11-24 — Antigravity (Riplatki) — 12 Gameplay, Terrain, Monster & UI Fixes
- **Summary of Changes:** Resolved all 12 reported gameplay, terrain, monster, radio, and UI bugs in `"The game part"` (`placeId: 93445054108906`):
  1. **Porch Lurker External Tell on Mesh Houses (`PorchMonsterController`):** Pushed Lurker `+2.6` studs visibly onto the porch outside solid mesh walls, added a flickering crimson `PorchTellLight` `PointLight`, glowing neon pinpoint eyes, and periodic raspy audio tells while lurking.
  2. **Cargo Monster Swerve-Off & Open-Door Bumper Grip (`CargoMonster` & `CargoMonsterController`):** Added vigorous left/right driver swerve counterplay (matching `GremlinMonster`) so drivers can whip the Cargo Monster off without leaving the truck; when `RearDoorsOpen == true`, repositioned him hanging low off the rear floor sill with both arms gripping the bottom edge hauling himself into the bay instead of floating.
  3. **Package Stepping Fling Fix (`PackageService`):** Registered `"PlayerBody"` collision group with `PhysicsService:CollisionGroupSetCollidable("CargoBox", "PlayerBody", false)` and assigned player characters to `"PlayerBody"` so walking over packages never flings them while boxes still collide solidly with the van & ground.
  4. **Slope Rotation, Missing Road-Border Slopes, House Grass Clipping & River House Exclusion (`ChunkBuilder` & `MapService`):** Fixed East/West `ElevationSlopeWedge` `yaw` (`+pi/2` East, `-pi/2` West so tall faces always meet the high chunk); added `ElevationSlopeWedge` generation along `BuildRoadChunk` borders facing higher forest chunks; forced `GetForestSlabYOffset` to `0` on any cell adjacent to a road/house so grass never clips into houses; added `isPointInAnyBridgeRiver` checks on delivery houses (flipping sides), decorative houses (skipping), and yard props so nothing spawns on rivers.
  5. **Door Monster 1st-Person Camera Lock (`DoorMonsterController`):** Saved the player's camera mode/zoom on `Threat`/`CrawlingCab` and switched to `Enum.CameraMode.LockFirstPerson` during the rip-out struggle, restoring their exact previous camera mode when the monster leaves (`Repelled`/`KickedOff`).
  6. **Cab Radio `[R]` Keybind & Cassette Selector Menu (`ShiftService`, `VanAudioController`, `VanController`, `VanImmersionController`):** Persisted all found tapes in `CollectedTapesList`, added `RADIO_CHANNELS[4]` cassette playback + `SetRadioChannel()`, wired `[R]` (and `CabRadioBtn`) to toggle a retro `CassetteRadioMenuGui` listing FM stations and all collected cassettes.
  7. **Warehouse Missed-Packages Return Chute (`Workspace.StartArea.MissedPackagesChute` & `ShiftService`):** Built an industrial Return Chute inside `StartArea` (auto-relocates with every depot), tagged undelivered shift boxes as `MissedPackage` on return to depot, required dropping/returning them into the chute (via `[E]` prompt or tossing into `DropZone`) before starting the next shift.
  8. **Reverted Creepy Crawlie & Door Monster Struggle Bars to Classic UI (`CreepyCrawlieController` & `DoorMonsterController`):** Replaced pixel-frame `CrawlieStrugglePrompt` and `DoorMashHUD` with the classic `ClassicStruggleBar` and `ClassicDoorMashBar` dark-red fill bars.
- **Verification:** `loadstring` passed across all 11 modified scripts (`0` errors); Play Solo verified `0` game script errors, `BoxVsPlayer=false`, `ReturnChute=true`, `ClassicDoor=true`, `ClassicCrawlie=true`, `Wedges=123`.
- **Studio Paths Modified/Created:** `ChunkBuilder`, `MapService`, `CargoMonster`, `CargoMonsterController`, `PorchMonsterController`, `DoorMonsterController`, `CreepyCrawlieController`, `PackageService`, `ShiftService`, `VanAudioController`, `VanController`, `VanImmersionController`, `Workspace.StartArea.MissedPackagesChute`.

## 2026-11-24 — Antigravity (Riplatki) — Custom ProximityPrompt Struggle UI & Keep Missed Boxes Alive
- **Summary of Changes:**
  1. **True Old Struggle UI — Custom ProximityPrompt Ring Template (`CreepyCrawlieController` & `DoorMonsterController`):** Replaced bottom struggle bar frames with real `ProximityPrompt` instances (`Style = Enum.ProximityPromptStyle.Custom`, `CustomRingProgress` attribute, `Exclusivity = AlwaysShow`): `CrawlieBreakFreePrompt` on the grabbed player's character for Creepy Crawlies, and `DoorMashCustomPrompt` on `activeRig.promptAnchor` during `Threat`/`CrawlingCab` for the Door Monster.
  2. **Missed Boxes Preserved for Warehouse Return Chute (`ShiftService`):** Removed `PackageService:ClearEmergencyBoxes()` from `arriveAtDepotAndPrepNext()` and tagged both `DeliveryBox` and `EmergencyBox` leftovers as `MissedPackage` so undelivered shift boxes stay in the van/world until players actually carry or toss them into `Workspace.StartArea.MissedPackagesChute`.
- **Verification:** `loadstring` syntax check passed (`Errors=0`), saved to Team Create.
- **Studio Paths Modified:** `ServerScriptService.Server.Services.ShiftService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.CreepyCrawlieController`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController`.

## 2026-11-24 — Antigravity (Riplatki) — Fix Missed Boxes Deletion in `arriveAtDepotAndPrepNext`
- **Summary of Changes:** Fixed the actual root cause of missed boxes disappearing at shift end in `ShiftService` and `ChuteService` (`"The game part"`, `placeId: 93445054108906`):
  - The previous edit had matched `prepareInitialShift()` instead of `arriveAtDepotAndPrepNext()`, leaving `PackageService:ClearEmergencyBoxes()` at line 725 still deleting all leftover boxes on depot arrival.
  - Restored `prepareInitialShift()` cleanly, removed `ClearEmergencyBoxes()` from `arriveAtDepotAndPrepNext()`, moved the `MissedPackage` tagging & `MissedPackagesRemaining` tracking directly into `arriveAtDepotAndPrepNext()`, and guarded `ChuteService:277` against ever destroying `MissedPackage` boxes.
- **Verification:** Confirmed `ClearEmergencyBoxes()` only exists in `prepareInitialShift()` (Shift #1 init), `MissedPackage` tagging runs in `arriveAtDepotAndPrepNext()`, `loadstring` passed (`Syntax=true`), saved to Team Create.
- **Studio Paths Modified:** `ServerScriptService.Server.Services.ShiftService`, `ServerScriptService.Server.Services.ChuteService`.

## 2026-11-24 — Antigravity (Riplatki) — Blender PBR Interior Houses Remake & Subtle Porch Lurker Tells
- **Summary of Changes:** Remade all 3 `HorrorKit_Houses` (`House_A_Cabin`, `House_B_Suburban`, `House_C_Ranch`) in Blender 5.3 as real multi-`MeshPart` PBR models with full hollow interiors and overhauled the Porch Lurker (`"The game part"`, `placeId: 93445054108906`):
  1. **Blender 5.3 Multi-Mesh Interior Houses + `2048×2048` PBR Atlas (`Assets/Houses/*`):** Built faithful, higher-detail 3D models matching the exact silhouettes of all 3 original houses (`House_A_Cabin` rustic cabin on concrete piers with broken right porch railing & stove-pipe chimney; `House_B_Suburban` 2-story slate-blue colonial with centered attic dormer, brick chimney, concrete porch & unboarded 2nd-story center window; `House_C_Ranch` two-tone brick-wainscot mid-century ranch with broken left shutter & attached right-side carport + tire tracks), each split into 6 separate `MeshPart`s (`Exterior`, `Interior` with long dark hallways/wainscoting/crooked frames/parlor furniture/stairs, hinged `FrontDoor`, translucent `WindowGlass`, `WindowBoards`, and `PorchLight` with `PorchBulbLight`) with `PreciseConvexDecomposition` collisions.
  2. **Open Cloud Import & Multi-Mesh Chunk Pooling (`ChunkBuilder` & `WristService`):** Uploaded & imported the 3 `.fbx` house models (`106831249121217`, `120753429443047`, `118699968055391`) and PBR maps into `Workspace.MapModels.HorrorKit_Houses` and `ReplicatedStorage.Assets.MapModels.HorrorKit_Houses`; upgraded `ChunkBuilder` (`modelTemplates` / `modelPool` / `SpawnedHorrorHouse` tag) and `WristService` to clone, pivot, and pool multi-`MeshPart` `Model` houses cleanly alongside aligned `DropoffPad`s.
  3. **Porch Lurker Subtle Interior & Window Tells (`PorchMonster` & `PorchMonsterController`):** Removed the external `PorchTellLight` red spotlight and outside `+2.6` pose; implemented 4 organic horror tells using the separate house parts:
     - **`CrackedDoor`:** `FrontDoor` sits ajar (`~30°–35°`) into the pitch-black interior hallway where the Lurker watches silently from the dark with faint pale eye catchlights.
     - **`HallwayStalk`:** `FrontDoor` starts nearly shut (`2°`) until the player approaches within `36` studs, then slowly creaks open by itself (`33°`) into the dark hallway.
     - **`WindowPeek`:** `FrontDoor` stays shut while the Lurker peers silently from behind the dark front window glass / between crooked nailed boards.
     - **`UpperWindow` (`House_B_Suburban`):** Lurker stands in the dark 2nd-story landing staring down through the unboarded upstairs center window.
     - Stepping onto the porch without flashing flings `FrontDoor` violently wide open (`106°`) as the Lurker bursts out; shining the tactical Flashlight (`[F]`) for `1.0s` drives it deeper into the dark house and slams `FrontDoor` shut.
- **Verification:** `loadstring` passed across all modified scripts (`0` errors); Play Solo verified `7` multi-`MeshPart` houses spawned with `0` console errors, `HasRedTellLight=false`, `CrackedDoor` (`DoorAngleDeg=35.0°`, `HorizDistToHallwayAnchor=1.69`), and `WindowPeek` (`DoorAngleDeg=0.05°`, `HorizDistToWindowAnchor=1.30`).
- **Studio Paths Modified:** `Workspace.MapModels.HorrorKit_Houses`, `ReplicatedStorage.Assets.MapModels.HorrorKit_Houses`, `ServerStorage.Modules.ChunkBuilder`, `ServerStorage.Modules.Monsters.PorchMonster`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.PorchMonsterController`, `ServerScriptService.Server.Services.WristService`.

## 2026-11-24 — Antigravity (Riplatki) — Blender Plugin Package v2 House Fixes & 83,622-Part Lag Elimination
- **Summary of Changes:** Resolved all Blender house geometry/visual defects, uploaded Package v2 directly through `roblox-blender-plugin`, and eliminated the root cause of severe in-game lag in `"The game part"` (`placeId: 93445054108906`):
  1. **Root Cause of In-Game Lag — `VanCamController` Exponential $2^N$ Recursive `ViewportFrame` Cloning Bug (`83,622` parts -> `2,028` parts):**
     - `CamMonitor` resides inside `DeliveryVan.CabInterior`. Because `populateViewportScene(van, vp, isMain)` iterated `CabInterior:GetDescendants()` without skipping `WorldModel` / `ViewportFrame` / `SurfaceGui` descendants, running `populateViewportScene` 6 times (`LiveViewport` + `Tile1..Tile5`) recursively cloned every previous viewport's `WorldModel` ($1,354 \rightarrow 2,644 \rightarrow 5,288 \rightarrow 10,576 \rightarrow 21,152 \rightarrow 42,304$ = **83,622 instances** inside `CamMonitor`!).
     - This caused a 10-second startup script execution timeout, inflated `Workspace` to **99,809 descendants** (`94,876` 3D primitives), stretched `AssetPreloadController` startup to `83.77s`, and forced Roblox's UI renderer to render 6 active `SurfaceGui` `ViewportFrame`s containing 83,622 parts every frame (~`20.1 FPS` / `49.7 ms` frame time).
     - **Fix:** Added `WorldModel` / `ViewportFrame` / `SurfaceGui` ancestor guards to `populateViewportScene`, filtered `Tile1..Tile5` multi-view grid clones to major hull parts (`Size.Magnitude >= 1.8`), staggered tile viewport creation across frames with `task.wait()` via `task.spawn`, and toggled `tData.vp.Visible = (activeChannel == 0)` in `applyChannelUI()` so inactive tile viewports never render during single-channel view.
  2. **Additional Frame-Time & Broadphase Optimizations (`DeliveryVan`, `RainController`, `ChunkBuilder`):**
     - Trimmed `930` non-interactive micro-detail parts in `DeliveryVan` (`CabDetail`, `ExtraDetail`, `Details`, `Wheels`) from raycast/touch broadphase (`CanQuery = false`, `CanTouch = false`) and `310` micro-parts from dynamic shadow casting (`CastShadow = false`).
     - Updated `RainController` so inactive pooled `GroundRipple` (`ImpactRipple_1..68`) `SurfaceGui`s set `Enabled = false` while parked at `HIDDEN_CF`.
     - Disabled dynamic cubemap shadow casting (`Shadows = false`) on procedural `PorchBulbLight` instances and set `CanQuery = false`, `CanTouch = false` on non-colliding `WindowBoards` / `WindowGlass` / `PorchLight` parts in `ChunkBuilder` and house templates.
  3. **Blender 5.3 House Geometry Fixes & Direct `roblox-blender-plugin` Package v2 Upload (`90428300875818`, `127027330354424`, `134137160596921`):**
     - **`House_C_Ranch` (`134137160596921` v2):** Raised forward left wing wall to the exact sloped roof underside (`wing_top_z`), built a 4-vertex sloped trapezoid cheek prism (`z_cy0` to `z_cy1`) closing the roof-to-wall sky gap without roof poke-through, eliminated diagonal brick/plaster corner Z-clipping, trimmed concrete wainscot caps clear of corners & crooked left shutter, added a porch ceiling soffit, separated carport/foundation/porch slabs, and centered `House_C_DropoffPad` in front of `FrontDoor` clear of the porch post.
     - **`House_B_Suburban` (`127027330354424` v2):** Eliminated side gable-to-wall seam and corner overlaps, added sloped dark gable rake bargeboards + continuous frieze bands, dropped main roof slopes `-0.30` onto eaves, embedded porch canopy into front wall, and extended attic dormer cheeks/roof `+4.5` deeper into the main roof.
     - **`House_A_Cabin` (`90428300875818` v2):** Added a solid dark-wood sub-deck beneath the 10 beveled porch planks + doorway threshold sill (0% see-through to grass), removed duplicate baked doormats (eliminating `DropoffPad` Z-fighting), flushed stairs against the porch beam, embedded porch roof `+0.5` into the front wall, and extended concrete piers/foundations/bottom steps down to `z_sink = -1.0`.
     - Hardened `ChunkBuilder` and `PorchMonsterController` (`findHousePart` + `hydrateHouseTemplate`) to support both `<Role>` and `<HouseName>_<Role>` child names from `PackageLink` models.
- **Verification:** `CamMonitor` descendants dropped from **83,622 -> 2,028** (`-97.6%`), total `Workspace` descendants from **99,809 -> 17,639** (`-82.3%`), 3D primitives from **94,876 -> 12,971** (`-86.3%`), `AssetPreloadController` startup from **83.77s -> 9.30s**, Client `Heartbeat` CPU time from **4.16 ms -> 1.87 ms**, `RenderStepped` Lua CPU time at **1.19 ms**, and **0 script errors/timeouts** in Play Solo. Saved Team Create version `457`.
- **Studio Paths Modified:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanCamController`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.RainController`, `ServerStorage.Modules.ChunkBuilder`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.PorchMonsterController`, `Workspace.DeliveryVan`, `Workspace.MapModels.HorrorKit_Houses`, `ReplicatedStorage.Assets.MapModels.HorrorKit_Houses`.

## 2026-11-24 — Antigravity (Riplatki) — Blender PBR Highway Landmark Props (`Landmark_CoveredBridge`, `Landmark_PoliceRoadblock`, `Landmark_BurningWreck`)
- **Summary of Changes:** Replaced the script-generated primitive highway landmarks in `ChunkBuilder` with real, reusable Blender 5.3 PBR prop `Model` assets in `"The game part"` (`placeId: 93445054108906`):
  1. **Blender 5.3 Multi-Mesh Props & `2048×2048` PBR Atlas (`Assets/Landmarks/*`):**
     - **`Landmark_CoveredBridge` (`106432914786725`):** Timber-framed weathered wooden covered bridge (`64.6W × 28.9H × 67.0L` with sunken concrete abutments, Howe X-truss diagonal bracing, planked half-walls, pitched shingle gable roof with exposed rafters, and hanging `Lanterns` carrying warm `PointLight`s), preserving full 2-lane van clearance.
     - **`Landmark_PoliceRoadblock` (`105103932872819`):** Detailed black-and-white police interceptor cruiser (sloped hood, push-bar bullbar, chrome grille, headlights, recessed `Glass` cabin, 4 wheels/rims, whip antenna) with separate `StrobeRed` / `StrobeBlue` Neon lightbar lenses + `PointLight`s and striped A-frame sawhorse `Barricades` + traffic cones.
     - **`Landmark_BurningWreck` (`125023158786703`):** Crumpled, half-rolled charred crashed sedan (`~11.3W × 8.1H × 15.2L`) with buckled popped-open hood tilted up exposing a glowing `EngineEmber` mesh (`Fire`, `Smoke`, and warm `PointLight`), 3 crooked scorched tires + 1 torn-off tire & scrap fender.
  2. **Real Prop Integration & Object-Pooled `ChunkBuilder` Refactor:**
     - Installed all 3 hydrated models (`LandmarkRoot`, `PreciseConvexDecomposition` collisions, Glass/Neon/VFX setup) into both `Workspace.MapModels.HorrorKit_Props` and `ReplicatedStorage.Assets.MapModels.HorrorKit_Props`.
     - Replaced all hardcoded `Instance.new("Part")` landmark builders in `ChunkBuilder.buildRareHighwayLandmark` with `addLandmarkModelToRecord` pooling from `HorrorKit_Props`, dynamically tagging/untagging `PoliceStrobeRed` and `PoliceStrobeBlue` on spawn/release.
- **Verification:** `loadstring` passed (`ChunkBuilder: OK`); Studio Edit captures verified clean silhouettes/PBR textures; Play Solo confirmed `Landmark_CoveredBridge` & `Landmark_PoliceRoadblock` spawn from `HorrorKit_Props` with `PoliceStrobeRed`/`PoliceStrobeBlue` pulsing and `0` errors.
- **Studio Paths Modified:** `Workspace.MapModels.HorrorKit_Props`, `ReplicatedStorage.Assets.MapModels.HorrorKit_Props`, `ServerStorage.Modules.ChunkBuilder`.

## 2026-11-24 — Antigravity (Riplatki) — Blender PBR Return Chute Remodel (`MissedPackagesChute`)
- **Summary of Changes:** Remodeled `Workspace.StartArea.MissedPackagesChute` in **Blender 5.3** (`BlenderReturnChute`, `assetId: 74038970130832`) to match the industrial detail and palette of `DeliveryChute`, `DepotFuelPump`, and `VanUpgradeStation` (`"The game part"`, `placeId: 93445054108906`):
  1. **Blender 5.3 Multi-Mesh Prop & `2048×2048` Industrial PBR Atlas (`Assets/ReturnChute/*`):** Built `ReturnChute_Main` (diamond-plate steel plinth with diagonal black-and-amber hazard chevron skirt, 2 safety bollards, 4 bolted I-beam portal columns with hazard base sleeves, flanged vertical return shaft with top exhaust stacks & side pneumatic pipe, recessed `RETURN CHUTE` marquee box with corner rivets & rain hood, angled 6-roller steel conveyor hopper with amber guide rails & 7 hanging rubber strip-curtain flaps, lower crimson louvered service cabinet, and side control console box with analog gauges, red pull-lever & E-stop) plus 3 separate emissive Neon meshes (`ReturnChute_LightsWhite`, `ReturnChute_LightsAmber`, `ReturnChute_LightsRed`).
  2. **Warehouse Integration & Functional Preservation:** Installed `BlenderReturnChute` inside `Workspace.StartArea.MissedPackagesChute` facing `+X` flush on the warehouse floor (`Y = 1.91`) next to `DeliveryChute`, added `ReturnSignPlate` (`RETURN CHUTE` / `MISSED PACKAGES // DROP HERE` `SurfaceGui`) and warm `SpotLight`s + throat `PointLight`, and preserved `DropZone` + `ReturnMissedPackagePrompt` intact for `ShiftService`.
- **Verification:** Studio `Edit` captures verified alignment, lighting, and unclipped marquee signage next to `DeliveryChute`; Play Solo confirmed `DropZone` and `ReturnMissedPackagePrompt` active with `0` script errors.
- **Studio Paths Modified:** `Workspace.StartArea.MissedPackagesChute`.

## 2026-11-24 — Antigravity (Riplatki) — Return Chute v2: Enlarged Hollow Hopper, Wall Ductwork & Pull-Lever Shutter Cycle
- **Summary of Changes:** Upgraded `Workspace.StartArea.MissedPackagesChute` (`BlenderReturnChute` v2, `assetId: 107222237118974`) and `ShiftService` in `"The game part"` (`placeId: 93445054108906`):
  1. **Blender 5.3 Geometry & Wall-Connected Industrial Ductwork (`Assets/ReturnChute/*`):** Enlarged the hollow intake hopper (`8.4W × 4.8H` opening, `7.2` studs deep with 7 brushed-steel rollers and `ChuteColliders` so packages sit physically inside), extended the tall vertical shaft `90°` backward into a flanged horizontal duct with bolted wall-mount collar, 2 diagonal I-beam support struts, right-flank pneumatic vacuum pipe & cyclone/blower tank embedded into `Main_Wall_East` (`X = -132.1`), plus a side lever control pedestal.
  2. **Animated Shutter, Pull-Lever & Green/Red Status Lights (`ShiftService`):** Removed touch-to-consume and `DropZone` prompt auto-pickup; players now drop individual `MissedPackage` boxes into the hopper and pull `LeverPivot.PullLeverPrompt` (`[E]`). Pulling the lever animates `ReturnChute_Lever` down, turns `ReturnChute_StatusLights` + `PointLight`s **Red**, slams `ReturnChute_ShutterDoor` closed, consumes all `MissedPackage` boxes inside `DropZone`, and **3.0 seconds later** reopens the shutter, resets the lever, and restores **Green** lights.
  3. **Warehouse Clearance Fix:** Relocated `PalletJack` clear of the chute plinth (`(-121, 2.5, 307)`) and trimmed `DeliveryChute.ChuteColliders.Pallets_R` (`Size = 8.5 × 4.8 × 6.8`) behind the hopper back wall.
- **Verification:** `loadstring(ShiftService.Source)` passed; Studio Edit capture verified wall ductwork alignment and unobstructed hopper; Play Solo confirmed dropped `MissedPackage` stayed inside `DropZone` until `PullLeverPrompt` fired (`closedY = 6.96`, `Red`, `boxGone = true`, `reopenedY = 11.81` & `Green` after `3.0s`) with `0` script errors.
- **Studio Paths Modified:** `Workspace.StartArea.MissedPackagesChute`, `Workspace.StartArea.DeliveryChute.BlenderDeliveryChute.ChuteColliders.Pallets_R`, `Workspace.StartArea.WarehouseDecor.WarehouseProps.PalletJack`, `ServerScriptService.Server.Services.ShiftService`.

## 2026-11-24 — Antigravity (Riplatki) — Non-Destructive Blender 5.3 Concept Remodels (`DeliveryVan_ConceptRemodel` & `ColossalChaser_ConceptRemodel`)
- **Summary of Changes:** Built two standalone, non-destructive Blender 5.3 PBR concept remodels in `Workspace.ConceptRemodels` inside `"The game part"` (`placeId: 93445054108906`), leaving the original `Workspace.DeliveryVan`, `Workspace.MonsterModels.Monster6_Skinwalker`, and all game scripts completely intact:
  1. **`DeliveryVan_ConceptRemodel` (`assetId: 111320252555102`, `Assets/VanConcept/*`):** 8-mesh *Graveyard Express Unit 13* concept (`14.2W × 17.9H × 34.3L`) placed at `(-50, 1.91, 315)` facing `+X` with a `2048×2048` 4×4 PBR atlas, beveled armored cab & hood scoop, tubular bullbar & skid plate, mud-terrain treaded tires with lug nuts, visible cab interior behind `Glass` windows, expedition roof rack (spare tire, twin drums, crimson jerrycan, ladder, whip antenna), Neon headlights/lightbar/taillights, and `SurfaceGui` livery plates (`GRAVEYARD EXPRESS // DELIVERIES - DAY & NIGHT`, `UNIT 13 // DON'T LOOK BACK`).
  2. **`ColossalChaser_ConceptRemodel` (`assetId: 104783439851757`, `Assets/ColossalConcept/*`):** 7-mesh organic lofted *Colossal Broken-Legged Skinwalker* concept (`47.2W × 46.4H × 165.6L`) placed at `(135, 0.0, -81.7)` facing `-Z` beside `Monster6_Skinwalker` with a `2048×2048` 4×4 organic horror PBR atlas, sculpted stag skull & unhinged fanged jaw, towering branched antlers, 10 erupting dorsal vertebrae, exposed wet crimson rib-cavern, asymmetric sinuous clawed crawling arms, shattered dragging hind legs with exposed bone shards, and glowing Neon amber-gold eyes.
- **Verification:** Blender 3-angle renders and Studio `Edit` side-by-side captures verified clean proportions, ground flushness (`Y = 1.91` for van, `Y = 0.00` for chaser), and confirmed `Workspace.DeliveryVan` (`19` children) and `Workspace.MonsterModels.Monster6_Skinwalker` (`172` descendants) are untouched.
- **Studio Paths Modified:** `Workspace.ConceptRemodels` (new folder only).

## 2026-11-24 — justhyne1205 (via Antigravity) — Corporate Purge Protocol & Factory Timer-Expiry Fix
- **Summary of Changes:** Fixed the factory loitering / timer-expiry grass-field bug and implemented the **P.A.R.A.L.L.A.X. Corporate Purge Protocol** in `"The game part"` (`placeId: 93445054108906`):
  1. **No-Relocation Guard (`ShiftService`):** Prevented `enterDepotApproach(true)` from calling `MapService:ReserveAndRelocateDepot()` while `DeliveryVan` has not departed or is still inside the Factory, triggering `triggerFactoryPurgeExecution(true)` instead and resetting the shift cleanly to `Prep` in place (`-$50` compliance fine) after liquidation.
  2. **Factory Loitering & Bay Lockdown (`ShiftService`):** Tracks departure (`35s` grace window -> `15s` warning synchronized with the final `15s` of shift time). During `"Warning"`, pulses all `StartArea` warehouse lights between sickly amber and crimson (`2.2–5.5 Hz`). At `50s` or timer expiry while loitering, drops a solid animated `PurgeLockdownShutter` across `Bay_Rollup_Door`, cuts lights to `0` (`1.1s` blackout), triggers overhead electrical sparks, emits crimson neurotoxin fog (`FactoryPurgeFX`), strobes warehouse lights at `0.12s`, and executes all players remaining inside the Factory with `CorporatePurge` (`DeathService`).
  3. **Unsettling Warped Purge Audio Rig (`AudioController` + synthesized WAV assets):**
     - Synthesized `Assets/audio/PurgeAlarm_HappyDistorted.wav`, `PurgeLockdown_SlamAndPowerDown.wav`, and `PurgeExecution_Liquidation.wav` (kept untracked locally as backup custom uploads via `CUSTOM_PURGE_*_ID`).
     - Added live `SoundService.GameMusicAudio` Purge rig (`PurgeKlaxonBuzz`, `PurgeHeartbeat`, `PurgeChimeWarped`, `PurgeSlamSfx`, `PurgeBoomSfx`, `PurgeArcSfx`, `PurgePowerDownSfx`, `PurgeGasSfx`, `PurgeShriekSfx`, `PurgeFlatlineSfx`): warps & saturates the cheerful `FactoryTheme` (`TapeSaturation.Level` up to `0.68`) + surges the detuned `FactoryUndertone` carousel alongside downward pitch-bending major-to-tritone chimes, distorted PA klaxon, accelerating heartbeat, bay slam, electrical arcs, neurotoxin vent hiss, metallic shriek, and biometric flatline.
  4. **CRT Compliance UI & Shake (`ShiftController`) + Death Dossier (`DeathService`):** Added persistent `PixelGame_PurgeOverlay` (pulsing crimson border vignette, glitching `[ ^_^ ] / [ X_X ]` Compliance AI terminal banner, countdown readout, and bounded `Humanoid.CameraOffset` slam/execution shake) plus `ENTITY_DOSSIERS.CorporatePurge`.
- **Verification (`Play Solo` on `"The game part"`):** Verified `10/10` Purge sounds loaded (`IsLoaded == true, TimeLength > 0`), `94/94` preloaded assets (`0` console errors), `DebugPurgeWarning` (`PurgeState=Warning, AlertVis=true, VigVis=true, TapeDist=0.34`), and full `DebugPurgeExecute` -> `Lockdown` (`ShutterPos=(-39.1,16.4,177.9), ShutterCol=true`) -> `Executing` -> `CorporatePurge` kill -> clean post-purge recovery (`FinalPurgeState=None, FXCleaned=true, SlabDrift=0.00`).
- **Studio Paths Modified:** `ServerScriptService.Server.Services.ShiftService`, `ServerScriptService.Server.Services.DeathService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.AudioController`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController`.
- **Repository Files Modified:** `DEVLOG.md` (local untracked audio helpers/WAVs in `Assets/audio/`).

## 2026-11-24 — justhyne1205 (via Antigravity) — Factory Departure Garage Shutter & Driveway Lockout Barricades
- **Summary of Changes:** Sealed the Factory bay against re-entry once the crew and `DeliveryVan` depart (or after Purge execution) in `"The game part"` (`placeId: 93445054108906`):
  1. **Dual Garage Shutter + Driveway Barricades (`ShiftService.sealFactoryBehindCrew` / `clearFactoryLockout`):** Once every alive player and `DeliveryVan` vacate the Factory during `Phase = "Active"` (whether on a normal departure or escaping a Purge Warning), or after a Purge executes stragglers while survivors remain outside, drops an animated metal `LockoutGarageShutter` across `Bay_Rollup_Door`, spawns 3 A-frame hazard barricades + 4 cones + `FACILITY SEALED // SHIFT ACTIVE // COMPLETE DELIVERIES` signboard + full-height `LockoutDrivewayBarrierWall` (`78 × 48 × 3.5`) across the `Bay_Floor_Apron` mouth inside `Workspace.FactoryLockoutFX`, and automatically unseals on `enterDepotApproach`, `prepareInitialShift`, `beginActiveShift`, and `ResetEverythingToZero`.
  2. **Lockout Slam SFX (`AudioController`):** Listens to `FactorySealSeq` / `FactorySealed` to trigger distance-attenuated `PurgeSlamSfx` + `PurgeBoomSfx` behind departing players.
- **Verification (`Play Solo` on `"The game part"`):** Verified escaping during `PurgeState = "Warning"` restores lights (`PurgeState = "None"`), deploys `FactoryLockoutFX` (`55` parts, `LockoutGarageShutter` at `(-39.12, 16.41, 177.93)`, `LockoutDrivewayBarrierWall` at `(-39.12, 25.11, 142.63)`), fires `PurgeSlamSfx` (`Vol = 0.315`), hides `PixelGame_PurgeOverlay` (`AlertVis = false`), and physically blocks walk-back re-entry at `Z = 140.35` with **`0` console errors**.
- **Studio Paths Modified:** `ServerScriptService.Server.Services.ShiftService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.AudioController`.
- **Repository Files Modified:** `DEVLOG.md`.

## 2026-11-24 — Antigravity (Riplatki) — Rolling Blender Monster Encounter Board & Multi-Warehouse Fix
- **Summary of Changes:** Remodeled, relocated, and fixed multi-warehouse spawning for `Workspace.StartArea.MonsterEncounterCorkboard` (`BlenderEncounterBoard`, `assetId: 95663046882279`) in `"The game part"` (`placeId: 93445054108906`):
  1. **Blender 5.3 Rolling Archive Board (`Assets/EncounterBoard/*`):** Built a detailed double-sided rolling corkboard (`15.1W × 11.3H × 4.7D`) with `2048×2048` PBR textures, 4 swivel caster wheels with crimson foot-brake pedals, hazard-chevron outrigger skids, slotted evidence shelf with archive banker boxes/clipboard/flashlight/caution tape, side grab-handles & conduit, marker/pushpin tray, X-ribbed rear steel backing, and an overhead cantilevered 3-lamp floodlight hood.
  2. **Relocated & Visible in Edit Mode:** Moved from the cramped runtime-only conveyor spot (`(-24, 8.2, 389.5)`) to the open main bay next to `EmployeeLeaderboardBoard` (`(16, 1.91, 346)` angled toward `SpawnLocation`), pre-populated `CorkboardDisplay` (`CorkboardSurface` 6×2 Polaroid grid) and self-lit `BoardLights` directly in **Edit mode**.
  3. **Multi-Warehouse Relocation Fix (`MapService` + `ShiftService`):** Because `MonsterEncounterCorkboard` now lives in `StartArea` in Edit mode, `MapService.captureDepotParts()` automatically includes it in `BulkMoveTo` to Warehouse #2+; also added a `DescendantAdded` registration guard in `MapService` for any runtime `StartArea` parts and updated `ShiftService.setupDepotLifeProps()` to bind live `DeliveryVan` Polaroid unlocks onto the Edit-mode board.
- **Verification:** `loadstring` passed on `MapService` and `ShiftService`; Studio Edit screenshots verified Edit-mode Polaroid visibility, caster wheels, and placement; Play Solo verified live `GremlinActive` Polaroid unlock (`false -> true`) and `MapService:ReserveAndRelocateDepot(1)` relocating the board with `0.000` delta relative to `EmployeeLeaderboardBoard` and `0` script errors.
- **Studio Paths Modified:** `Workspace.StartArea.MonsterEncounterCorkboard`, `ServerScriptService.Server.Services.MapService`, `ServerScriptService.Server.Services.ShiftService`.

## 2026-11-24 — Antigravity (Riplatki) — Monster Morph Overhaul (Original Audio, Tree/Bird Roar Physics, Morph VFX & Distinct Attack Animations)
- **Summary of Changes:** Overhauled the Developer Monster Morph / Pilot system across `WristService`, `WristMenuController`, and `ReplicatedStorage.Assets.Sounds.MonsterMorph` in `"The game part"` (`placeId: 93445054108906`):
  1. **Original Synthesized Monster Audio (`Assets/audio/MonsterMorph/*`, `ReplicatedStorage.Assets.Sounds.MonsterMorph`):** Synthesized and uploaded 5 original multi-layered `.wav` roar/vocal assets (`Roar_ColossalChaser`: `83130791901616`, `Roar_PhantomSemi`: `117384995706556`, `Roar_StareFogPhantom`: `125843600637212`, `Roar_CreepyCrawlie`: `108782678403113`, `Roar_FeralSlasher`: `78995911721384`) paired with per-monster spatial DSP (`Equalizer`, `Distortion`, `Reverb`) and `420`-stud deafening rolloff on `Colossal Chaser`.
  2. **Colossal Roar Tree-Shaking & Startled Bird Flocks (`WristMenuController`):** `Colossal Chaser` `[Q]` Roar triggers `shakeTreesNearRoar` (damped `7.5 Hz` sway + falling leaf bursts across nearby trees within `155` studs), `spawnStartledBirds` (`16` animated 3D flapping crows erupting skyward with spatial caw SFX), sonic wave rings, and `260`-stud camera quake + FOV punch.
  3. **Distinct `[E/LMB]` vs. `[R]` Animations & Full Morph VFX (`WristService` + `WristMenuController`):**
     - *Colossal Chaser:* Alternating L/R `"ColossalSlam"`, `"PickupVan"` (2.65s scoop -> overhead hoist -> jaw crunch -> forward hurl with `ClientLiftedVan` clone), and `"ThrowPlayer"` (snatch -> sideways coil -> cross-body fastball whip), plus palm-plant step dust VFX.
     - *All Other Morphs:* Distinct attack/special animations for `Phantom Semi`/`Ambient Traffic` (`SpiderRam` vs. `SpiderVault` + sprint sparks), `Creepy Crawlie` (`CrawlieBite` vs. `RipInHalf` on skinned bones), `Door Ripper` (`FeralSlash` vs. `RipCab`), `Forest Hunter` (`AntlerGore` vs. `PredatorCharge`), `Cargo Monster` (`WingSwipe` vs. `WingBreach`), `Stare Phantom`/`Fogwardens` (`PsychicBlast` vs. `ShadowBlink`), and `Gremlin`/`Window`/`Porch`/`Hitchhiker` (`FrenzyBite` vs. `Sabotage`/`AmbushPounce`), plus van-break debris shards/sparks/smoke (`PilotHitVanSeq`).
- **Verification:** `loadstring` passed on `WristService` and `WristMenuController`; Play Solo verified `16` startled crows on Colossal Roar, `ColossalSlam` alternating `L -> R`, `ThrowPlayer` & `PickupVan` (`PilotHitVanSeq`), and distinct styles on `Creepy Crawlie` (`CrawlieBite`/`RipInHalf`), `Door Ripper` (`FeralSlash`/`RipCab`), and `Phantom Semi` (`SpiderRam`/`SpiderVault`) with `0` script errors.
- **Studio Paths Modified:** `ReplicatedStorage.Assets.Sounds.MonsterMorph`, `ServerScriptService.Server.Services.WristService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController`.

## 2026-11-24 — Antigravity (Riplatki) — Van-Only `[F]` Transparent Orange VHS Radio Overhaul
- **Summary of Changes:** Replaced the old radio UI and `[R]` conflict with a sleek van-only `[F]` transparent orange VHS radio system synced between Driver and Passenger in `"The game part"` (`placeId: 93445054108906`):
  1. **Removed Old Radio UI & `[R]` Conflict (`VanImmersionController`, `VanController`, `ShiftService`):** Removed `CassetteRadioMenuGui`, `[R]` radio keybinds, and outside-van radio playback so `[R]` exclusively controls windows and the radio only plays while seated inside `DeliveryVan` (auto-closing and muting on exit).
  2. **`[F]` Cab Stereo Prompt, Flashlight Guard & Co-Op Sync (`VanDrive`, `FlashlightController`, `PromptUIController`, `VanAudioController`):** Added `RadioPrompt` (`VanPromptRole = "CabFrontSeated"`, `DisplayKeyOverride = "F"`) on `CabDetail.Dash.RadioDisplay` for both `DriverSeat` and `FrontPassengerSeat`, guarded `[F]` in `FlashlightController` while seated in the van, expanded `VanAudioController` to `5` unlocked cab stations + collected porch cassettes (`GetUnlockedSongs`), and synced `SetRadio` through `VanControl` + `RadioChannelSeq` so both Driver and Passenger hear and control the same stereo.
  3. **Transparent Orange VHS 3-Song Box + Side Slider (`VanImmersionController`):** Built `VanVhsRadioGui` (`VhsRadioBox`) with CRT scanlines (`Tile_CRTScanlines`), animated VHS tracking bar, live `SP 00:00` tape counter, `[■ OFF]` button, `126px` clipped viewport showing strictly **3 unlocked songs at a time**, and a draggable glowing orange `SideSliderTrack` / `SideSliderThumb` + `"1-3/5 ▼"` indicator.
- **Verification:** `loadstring` passed on all 7 modified scripts; Play Solo verified `oldGui=false`, `RadioPrompt` enabled only for seated Driver/Passenger (`unseatCh=0 rpEnabled=false`), `SetRadio` synced across both `DriverSeat` (`ch2=2, vol=0.160`) and `FrontPassengerSeat` (`passCh=3, vol=0.160`), `flashOn=false`, and `0` errors in our scripts.
- **Studio Paths Modified:** `Workspace.DeliveryVan.VanDrive`, `ServerScriptService.Server.Services.ShiftService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.FlashlightController`, `PromptUIController`, `VanAudioController`, `VanController`, `VanImmersionController`.

## 2026-11-24 — Antigravity (Riplatki) — Fix `[F]` Van VHS Radio Keybind vs. `[C]` Switch Seat Prompt
- **Root Cause:** `SeatPrompt` on `DriverSeat` / `FrontPassengerSeat` kept `KeyboardKeyCode = Enum.KeyCode.F` even while `PromptUIController` relabeled the empty cab seat prompt to `[C] Switch seat`. Pressing `[F]` inside the van caused `ProximityPromptService` to consume `F` (`gp = true`), flashing the `[C] Switch seat` ring and aborting `VanImmersionController`'s `[F]` radio toggle.
- **Fix (`PromptUIController`, `VanImmersionController`):**
  1. `PromptUIController.syncSwitchSeatKeyCode` sets `KeyboardKeyCode = Enum.KeyCode.Unknown` locally while in `[C] Switch seat` mode and restores `Enum.KeyCode.F` on `PromptHidden` / `VanSeatRole` exit; `PromptButtonHoldBegan` / `PromptButtonHoldEnded` / `PromptTriggered` ignore switch-seat prompts, and `RenderStepped` highlights the ring only on `C`.
  2. `VanImmersionController` no longer drops `Enum.KeyCode.F` on `gp` while `isLocalFrontCabOccupant()` is true, and debounces `ToggleRadioMenu()` (`0.18s`).
- **Verification:** `loadstring` syntax checks passed; Play Solo with `user_keyboard_input` (`F`) verified `FrontPassengerSeat.SeatPrompt.KeyboardKeyCode = None` while seated in `DriverSeat`, `[F]` toggles `VhsRadioBox.Visible` (`true -> false`) with `gp = false`, passenger seat `[F]` opens `VhsRadioBox`, unseating restores both `DriverSeat` and `FrontPassengerSeat` `SeatPrompt.KeyboardKeyCode` to `F`, and `0` game errors in console.
- **Studio Paths Modified:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.PromptUIController`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanImmersionController`.

## 2026-11-24 — Antigravity (Riplatki) — Floating Backgroundless `BillboardGui` VHS Radio & First-Person Cursor Unlock
- **Summary of Changes:** Converted the Van `[F]` VHS Radio UI in `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanImmersionController` from a `ScreenGui` panel into a backgroundless floating 3D `BillboardGui` with first-person cursor unlock, and updated `PromptUIController` to clear overlapping cab prompts while open:
  1. **Floating 3D `BillboardGui` (`VanVhsRadioBillboard`):** Anchored in `PlayerGui` to `VhsRadioFloatAttachment` on `DeliveryVan.PrimaryPart` (`(0.62, 3.14, -9.05)` beside `CabDetail.Dash.RadioDisplay`), with `AlwaysOnTop = true`, `Active = true`, `MaxDistance = 18`, and `VhsRadioRoot.BackgroundTransparency = 1` (zero outer container/background/header—only the 3 clipped transparent orange VHS song buttons + CRT scanlines + active tracking bar + floating `SideSliderTrack`/`SideSliderThumb`). Updated `scrubToViewportMouse()` to project `VhsRadioFloatAttachment` via `WorldToViewportPoint` against `UserInputService:GetMouseLocation().Y` so slider scrubbing works in billboard space. Clicking the active song row toggles radio off (`[■ OFF]`).
  2. **First-Person Cursor Unlock & Prompt Clearing (`VanRadioCursorUnlockGui`, `PromptUIController`):** Added `CursorModalBtn` (`Active = true`, `Modal = true`) and `RunService:BindToRenderStep("VanVhsRadioCursor", Enum.RenderPriority.Camera.Value + 10, ...)` to keep `MouseBehavior = Enum.MouseBehavior.Default` + `MouseIconEnabled = true` after `CameraModule` (while still allowing Right-Click camera look), and set `VanRadioMenuOpen` attribute so `PromptUIController` hides overlapping `DeliveryVan` `CircularPrompt_*` circles while the radio menu is open.
- **Verification:** `loadstring` passed on both scripts; Play Solo (`LockFirstPerson` in `DriverSeat`) verified `[F]` opens `VanVhsRadioBillboard` (`CanvasPosition = 0, 0`, `VanRadioMenuOpen = true`, `Modal = true`, `Active = true`, `MouseBehavior = Default`, `MouseIconEnabled = true`, `enabledVanPromptsWhileOpen = 0`), `[F]` closes it (`bbEnabled = false`, `unlockEnabled = false`, `enabledVanPromptsAfterClose = 2`), and `0` game errors in console.
- **Studio Paths Modified:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanImmersionController`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.PromptUIController`.

## 2026-11-24 — Antigravity (Riplatki) — 7-Day Weekly Daily Login System & 100%-Scale Pixel CRT GUI (`THE horror driving game`)
- **Summary of Changes:** Implemented a repeating 7-day weekly attendance login system and 100%-scale 16-bit Pixel CRT GUI in `"THE horror driving game"` (`placeId: 124598324996118`):
  1. **Shared Weekly Schedule & Multi-Source Cosmetics/Emotes (`DailyLoginDefs`, `LobbyEmoteDefs`, `CosmeticDefs`, `NetDefs`):**
     - Added `ReplicatedStorage.Shared.DailyLoginDefs` defining a repeating 7-day weekly cycle: Day 1 (`+$100 CR`), Day 2 (`+1 Revive`), Day 3 (`+$175 CR`), Day 4 (shared-source **Crew Emote** unlock from `{NervousScan, LeanChill, FlashlightCheck, VictoryPump, PanicJitters}` with `+$200 CR` fallback if all owned), Day 5 (`+2 Revives`), Day 6 (`+$300 CR`), and Day 7 Weekly Jackpot (shared-source **Van Skin** unlock from `{MidnightBlack, HazardYellow, BloodRust, PhosphorGreen, AshenSlate}` with `+$400 CR & +1 Revive` fallback if all owned).
     - Added 2 new dual-source emotes (`VictoryPump` / `"SHIFT SURVIVOR"`, `PanicJitters` / `"CAFFEINE JITTERS"`) to `LobbyEmoteDefs` + R6/R15 `Motor6D` pose solvers & `[7]`/`[8]` hotkeys in `LobbyPlayerController`, and 2 new dual-source van skins (`PhosphorGreen` / `"PHOSPHOR DISPATCH"`, `AshenSlate` / `"ASHEN INTERCEPTOR"`) to `CosmeticDefs`, tagging daily-eligible shop items with `AllowDailyLogin = true` and `Sources = { "CreditsShop", "DailyLogin" }`.
  2. **Authoritative Persistence, Service & Cmdr Debug Tooling (`DataService`, `DailyLoginService`, `HubLobbyService`, `ServiceList`, `dailylogin`):**
     - Persisted `DailyLogin` (`CompletedInCycle`, `WeekNumber`, `LastClaimUtcDay`, `StreakDays`, `TotalClaims`, `DebugDayOffset`, `CycleRewardsLog`) in `Clockwork_Acc_v1` with UTC-day rollover into Week `N+1` after Day 7, `DailyLoginCanClaim` player attribute, and `DailyLoginAction` / `DailyLoginState` remotes.
     - Mounted physical courtyard board `Workspace.LobbyMap.LotProps.DepotBoard_DailyLogin` with `DailyLoginDisplay` `SurfaceGui` and `DailyLoginPrompt` (`[E]`).
     - Added Cmdr `dailylogin <status|advance|claim|reset>` command for testing multi-day & multi-week cycles.
  3. **100%-Scale Pixel Art UI (`StarterGui.PixelLobby_DailyLogin`, `StarterGui.PixelLobby_TopBar`, `DailyLoginController`, `HubLobbyController`):**
     - Built `StarterGui.PixelLobby_DailyLogin` exclusively with `UDim2.fromScale` / `UDim.new(scale, 0)` (zero `Offset` values), `UIAspectRatioConstraint`, `UITextSizeConstraint`, `AssetCatalog` 9-slice/dither/hazard/pip/icon textures (`ResampleMode = Pixelated`), and `Arcade`/`Code` typography.
     - Added `DailyBtn` + blinking `ReadyPip` to `PixelLobby_TopBar` (`NavButtons` adjusted in pure scale to fit all 8 nav buttons cleanly), auto-open on join when claimable (deferring behind `PixelLobby_Settlement`), live UTC reset countdown, and `UITheme` animations.
- **Verification:** Edit-mode checks confirmed `0` Luau syntax errors across all 15 touched/created scripts, `0` non-scale offset violations, and `0` `UIListLayout.SortOrder` violations; Edit `screen_capture` (`DailyLogin_UI_Preview`) verified crisp pixel layout; Play Solo verified auto-open (`InitAutoOpened=true`), `ReadyPip` toggling (`true -> false`), `DepotBoard_DailyLogin` display + prompt, full 7-day cycle + Week 2 rollover via `dailylogin` (`CreditsDelta=675`, `RevivesDelta=3`, Day 4 emote unlock, Day 7 `MidnightBlack` skin unlock & `ShowcaseVan` equip, `NervousScan` emote playback), `68/68` preloaded assets (`0` failed), and `0` console errors/warnings.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Shared.{DailyLoginDefs,LobbyEmoteDefs,CosmeticDefs,NetDefs}`, `ServerScriptService.Server.Services.{DataService,DailyLoginService,HubLobbyService}`, `ServerScriptService.Server.Core.ServiceList`, `ServerScriptService.Cmdr.Commands.{dailylogin,dailyloginServer}`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{DailyLoginController,HubLobbyController,LobbyPlayerController,LobbyPromptController}`, `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`, `StarterGui.{PixelLobby_DailyLogin,PixelLobby_TopBar}`, `Workspace.LobbyMap.LotProps.DepotBoard_DailyLogin`.
- **New Dependencies:** Remotes `DailyLoginAction`, `DailyLoginState`; Attribute `DailyLoginCanClaim`; Profile field `Clockwork_Acc_v1.DailyLogin`.
- **Next Steps / Known Issues:** Sync the 2 new `CosmeticDefs` van skins (`PhosphorGreen`, `AshenSlate`) into `"The game part"` (`placeId: 93445054108906`) `ReplicatedStorage.Shared.CosmeticDefs` when next editing the main game place so equipped Week 4–5 skins render inside shifts too; replace temporary `Icon_Clock` fallback on `DailyBtn` / `PixelLobby_DailyLogin` with custom `Icon_Calendar` pixel art during the next UI icon pass.

## 2026-11-24 — justhyne1205 (via Antigravity) — Corporate Shift Quota & Double-Down Extraction Loop (Idea #6)
- **Summary of Changes:** Implemented the escalating **Corporate Shift Quota & "Extract & Bank vs. Push Deeper" Double-Down Loop** in `"The game part"` (`placeId: 93445054108906`):
  1. **Authorized Extraction Tax Waiver & Tax-Free Streak Jackpot (`TaxConfig`, `TaxService`):** Extended `SettlementParams` and `TaxConfig.ComputeSettlement` / `TaxService` with `BaseTeamTaxOverride`, `BasePersonalTaxOverride`, and `StreakBonusNet`. Cleanly extracting after clearing Quota slashes base corporate tax from the standard `90% / 80%` audit rate down to `55% / 45% -> 40% / 32% -> 25% / 20% -> 12% / 10%` across cleared shifts while paying out the accumulated `StreakJackpot` `100%` tax-free into `DataService` `LobbyCurrency` (flushed via `DataService:FlushPlayer` before teleport).
  2. **Quota Target Engine, Double-Down Multipliers & Probation/Liquidation (`ShiftService`, `DeathService`):** Added per-shift `QuotaTarget` scaling, `DoubleDownTier` payout multipliers (`1.00x -> 1.35x -> 1.75x -> 2.25x -> 3.00x+`) across stop deliveries, shift bonuses, and contracts, accumulating `StreakJackpot` retention pots (`+$150 / +$250 / +$450 / +$650`) + `20%` surplus carryover, unanimous co-op `"VoteExtract"` vs. `"VotePushDeeper"` voting (`TeleportAsync` to Lobby `124598324996118` with Studio fallback reset), Probation Bailout (`1st` shortfall covered from `TeamCash` with `50%` Streak Pot confiscation), and `QuotaDefault` liquidation purge (`DeathService.ENTITY_DOSSIERS.QuotaDefault`) on repeat/unpayable default.
  3. **Horror Pacing & 3D Depot Fiscal Terminal (`MonsterService`, `MapService`):** Tightened `MonsterService` road threat breathing room on higher `DoubleDownTier` values via `Workspace.DoubleDownTier`, and added `StartArea.QuotaExtractionBoard` with live status trim lights and `OpenQuotaTerminalPrompt` between `ShiftContractsBoard` and `EmployeeLeaderboardBoard`.
  4. **16-Bit Pixel CRT Quota HUD & Decision Terminal (`ShiftController`):** Added top-left `QuotaStatusBar` progress meter + `ActionRow.QuotaTerminalBtn`, enhanced `PaystubModal` auto-transition + in-cab `TrackerDestBanner` quota readout, and built persistent `PixelGame_QuotaModal` with live `TaxConfig`-accurate split Decision Cards (`EXTRACT & BANK` vs. `DOUBLE DOWN`) and green `ExtractionReceipt` breakdown view.
- **Verification (`Play Solo` on `"The game part"`):** Verified `94/94` preloaded assets (`0` console errors), live `QuotaExtractionBoard` + `OpenQuotaTerminalPrompt`, Shift #1 Quota `$240` (`1.00x`) -> `VotePushDeeper` -> Shift #2 (`DoubleDownTier=1`, `1.35x`, `$480` Quota, `+$299` Streak Pot) -> `VoteExtract` (`+$2075` Credits banked, green `ExtractionReceipt`) -> `ConfirmPostExtractReset` clean reset to Shift #1, plus `Probation` bailout (`POT: +$149`, `PurgeState=None`) and repeat miss `QuotaDefault` liquidation (`Warning -> Executing`, `LastThreatSource="QuotaDefault"`).
- **Studio Paths Modified:** `ReplicatedStorage.Shared.TaxConfig`, `ServerScriptService.Server.Services.TaxService`, `ServerScriptService.Server.Services.DeathService`, `ServerScriptService.Server.Services.MonsterService`, `ServerScriptService.Server.Services.MapService`, `ServerScriptService.Server.Services.ShiftService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.ShiftController`.
- **Repository Files Modified:** `DEVLOG.md`.

## 2026-11-25 — Antigravity (Riplatki) — Woodland Ambiance System (Deer, Rabbits, Birds, Fireflies & Night Forest SFX)
- **Summary of Changes:** Added a 100% client-side, pre-pooled nocturnal woodland ambiance system (`WildlifeAmbianceController` registered in `ControllerList`) in `"The game part"` (`placeId: 93445054108906`):
  1. **Zero-Lag `BulkMoveTo` Pooling (`Workspace.ClientWildlifeAmbiance`):** Pre-allocated `165` anchored, non-collidable, shadowless parts (`0` Humanoids, `0` physics constraints) driven by a single `Workspace:BulkMoveTo` call per `Heartbeat`, with `Factory.Main_Floor_Slab` (+24-stud margin) exclusion so no wildlife spawns inside the warehouse.
  2. **Interactive Deer, Rabbits & Birds:**
     - **4 Deer (2 Antlered Stags + 2 Does):** Graze at the treeline, snap to `AlertFreeze` with glowing `Neon` headlight/flashlight eye-shine, occasionally trot across the road ahead (`CrossRoad`), and bolt into the woods (`Flee`) on approach or van horn (`VanBumpHonkSeq`).
     - **5 Cottontail Rabbits:** Ear-twitching sit idle, parabolic hopping arcs, and rapid bush darting when approached.
     - **7 Forest Birds:** `4` perching crows that flush skyward with `14 Hz` flapping wings and spatial caws when startled, plus `3` high circling night canopy gliders.
  3. **Small Forest Details & Self-Ducking Audio (`SoundService.WildlifeAmbianceAudio`):** Added `16` pulsing woodland firefly clusters, `8` wind-blown leaves, `6` headlight moths, and self-ducking ProSoundEffects night audio (`CricketsNightLoop`: `9112764891`, `LeavesRustleLoop`: `9116258071`, plus sparse 3D owl hoots `9117181540`/`9117182187` and crow caws `9118442066`) that mute inside the Factory and during monster chases.
- **Verification:** `loadstring` passed on `WildlifeAmbianceController` and `ControllerList`; Play Solo verified `165` parts (`0` Humanoids, `0` `CanCollide` parts), `0` active creatures and `~0` audio volume inside the Factory, `4` deer + `5` rabbits + `7` birds + `16` fireflies + `8` leaves + `6` moths (`46` moving, `0` NaNs) outdoors on the forest road, `VanBumpHonkSeq` startle reactivity, and `0` game errors in console.
- **Studio Paths Modified:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.WildlifeAmbianceController` (new), `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`.

## 2026-11-25 — Antigravity (Riplatki) — Colossal Chaser 4s Herald Entrance, Terrifying Roar, Monster Panic & Destructive Debris Overhaul
- **Summary of Changes:** Overhauled the Colossal Chaser (`ChaseMonster`, `MonsterService`, `AudioController`, `WildlifeAmbianceController`, `ChaseMonsterController`) in `"The game part"` (`placeId: 93445054108906`) so it heralds its arrival with terror and tears up the road:
  1. **4-Second Roar-First `"Herald"` Phase & Active Monster Flight (`ChaseMonster`, `MonsterService`):** Added a `4.0s` `"Herald"` pre-spawn state before `"Spawning"`. `MonsterService:ScareOffOtherMonsters()` immediately forces `ForestHunter` / `PorchMonster` into retreat and clears all other active road/van monsters (`ChaserScaredMonsterCount`), while client silhouettes bolt into the opposite treeline.
  2. **4-Second Dead Silence & Woodland Panic (`AudioController`, `WildlifeAmbianceController`):** Music, ambient drones, eerie wind, stingers, crickets, and leaves loops drop to `0` (`heraldSilenceAlpha`) during `"Herald"`, and `WildlifeAmbianceController` panics all nearby deer, rabbits, and crows into immediate flight.
  3. **Terrifying Multi-Layered Roar, Startled Bird Flock & Distant Tree-Moving Rumble (`ChaseMonsterController`):** Layered `Roar_ColossalChaser` (`83130791901616` + sub-octave bass + `Distortion` + forest `Reverb`), `Roar_FeralSlasher` shriek (`78995911721384`), and tectonic rumble (`9118747824`); erupted `26` articulated 3D flapping crows out of the woods (`HeraldCrow_*` + spatial caws); and staged a 3-wave distant tree-thrashing & leaf-burst sequence (`HeraldSwayTree_*`) with swelling rumble (`HeraldDeepRumble`), ground pebbles, and escalating screen shake before the Chaser crashes out.
  4. **Destructive Flying Debris & Shockwaves (`ChaseMonsterController`):** Raised pooled `BulkMoveTo` debris cap (`155` chunks, `52` scars) with ground-bounce physics, expanding `ChaserShockwave` rings, `12`-tree emergence topples with flying logs/foliage, and forward-hurled asphalt slabs on heavy impacts.
- **Verification:** `loadstring` passed on all 5 scripts; Play Solo verified `"Herald"` (`crows = 26`, `swayTrees = 6`, `rumbleVol = 0.60`, `scaredCount = 1`) -> `"Spawning"` (`chaserSpawned = true`, `toppledTrees = 12`, `debrisCount = 218`), and `0` game errors in console.
- **Studio Paths Modified:** `ServerStorage.Modules.Monsters.ChaseMonster`, `ServerScriptService.Server.Services.MonsterService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.AudioController`, `WildlifeAmbianceController`, `ChaseMonsterController`.

## 2026-11-25 — Antigravity (Riplatki) — 6 Gameplay, Model & UI Fixes (Bridge Alignment, No Moths, Edit-Mode Quota Board, Extract-to-Lobby, Missed-Shift Chaser, 4-Shift Quota)
- **Summary of Changes:** Applied 6 targeted fixes in `"The game part"` (`placeId: 93445054108906`):
  1. **Wooden Bridge Alignment (`Landmark_CoveredBridge`):** Fixed the `-6.03°` yaw offset on `Landmark_CoveredBridge_Structure` and `Landmark_CoveredBridge_Lanterns` (`173.97° -> 180.00°`) in both `ReplicatedStorage.Assets.MapModels.HorrorKit_Props` and `Workspace.MapModels.HorrorKit_Props` so covered bridges sit flush with the road.
  2. **Removed Headlight Moths (`WildlifeAmbianceController`):** Removed `MothSlot`, `mothPool`, `HeadlightMoth_*`, and headlight cone moth spawning.
  3. **Edit-Mode Industrial Quota Board (`Workspace.StartArea.QuotaExtractionBoard`, `MapService`):** Cloned the industrial `EmployeeLeaderboardBoard` model in **Edit mode** into `StartArea.QuotaExtractionBoard` (`(-35, 8.71, 366.7)`) with `"// CORPORATE QUOTA TERMINAL"` and `OpenQuotaTerminalPrompt`; updated `MapService` to bind to the Edit-mode board and display `SHIFT X/4` window progress instead of spawning the legacy box in script.
  4. **Extract-to-Lobby Fix (`ShiftService`, `ShiftController`):** Removed the 14s `finishPostExtractReset` fallback in `executeCleanExtraction` and `ConfirmPostExtractReset` so pressing **EXTRACT & BANK** teleports players to Main Lobby (`MAIN_MENU_PLACE_ID = 124598324996118`) instead of restarting Shift #1, and updated the button label to `>> RETURN TO MAIN LOBBY <<`.
  5. **Chaser Spawns on Missed-All-Packages Shift End (`ChaseMonster`):** Removed the `phase == "Return"` reset and wired `IncompleteShiftEnd` (`completedStops == 0` when shift ends) in `ChaseMonster:Update` to trigger the 4s `"Herald"` → `"Spawning"` chase back to the depot.
  6. **4-Shift Escalating Quota (`ShiftService`, `ShiftController`):** Replaced instant Shift #1 quota death with a **4-shift quota window** (`QUOTA_CYCLE_SHIFTS = 4`) where `quotaCycleEarned` accumulates across shifts, each missed shift raises `quotaTarget` (`+120 + doubleDownTier * 60`), and liquidation only triggers if quota is still missed after Shift #4.
- **Verification:** `loadstring` passed on all 5 scripts; Edit mode verified `Landmark_CoveredBridge` (`0.00, -180.00, 0.00`), `StartArea.QuotaExtractionBoard` + `OpenQuotaTerminalPrompt`, and `CameraType = Fixed`; Play Solo verified `mothCount = 0`, `isIndustrialBoard = true`, `aliveAfterMiss1 = true` (`SHIFT 2/4`, `$0 / $360`), `VoteExtract` not resetting to Shift #1, `ChaseMonster` spawning `"Herald"` (`IncompleteShift`) on missed-all-packages `Return`, and `0` game errors in console.
- **Studio Paths Modified:** `ReplicatedStorage.Assets.MapModels.HorrorKit_Props.Landmark_CoveredBridge`, `Workspace.MapModels.HorrorKit_Props.Landmark_CoveredBridge`, `Workspace.StartArea.QuotaExtractionBoard`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.WildlifeAmbianceController`, `ShiftController`, `ServerScriptService.Server.Services.MapService`, `ShiftService`, `ServerStorage.Modules.Monsters.ChaseMonster`.

## 2026-11-25 — Antigravity — Fix Lobby Van Skin Reset ("Turns White on Leave") & Fix `PartyService` Lobby-to-Game Teleport (`THE horror driving game`)
- **Summary of Changes:**
  1. **Lobby `DepartureVan` Skin Snapshot, Panel Targeting & Clean Reset (`ServerScriptService.Server.Services.HubLobbyService`):**
     - **Root Cause:** Leaving a `DepartureVan` called `applyPlayerCosmeticsToVan(nil, bay.Van)`, which defaulted to `paintId = "FactoryWhite"` (`Color3.fromRGB(224, 224, 228)`) and painted the dark-slate (`RGB(38, 46, 60)`) van white instead of restoring its original colors. In addition, `applyVanPaintColor` omitted the `Cargo` folder (walls & roof), checked live HSV values (causing dark skins like `MidnightBlack` to stick and accidentally painting `StepL/R`, `SkidPlate`, `FrontPlate`, `APillarL/R`, `Fascia`, and `SlidingDoor` rollers), and post-launch cleanup didn't reset cosmetics when all members left.
     - **Fix:** Added per-model `ensureVanSnapshot(vanModel)` caching the exact `15` exterior paintable body panels (`Cab.{FrontBlock,CabRoof,RearPillarL,RearPillarR,DoorLowerL,DoorLowerR,Hood}`, `Cargo.{WallL,WallR_Front,WallR_Above,WallR_Rear,Roof}`, `RearDoors.{RearDoorL,RearDoorR}`, `SlidingDoor.DoorPanel`) plus `Skull` bobblehead part/light defaults before any cosmetic mutation, using `"doorlock"` instead of `"lock"` so `Cab.FrontBlock` is never skipped. Calling `applyPlayerCosmeticsToVan(nil, vanModel)` now restores the original dark-slate `(38, 46, 60)` body, bone skull, and stock horn on `LeaveBay`, disconnect, and post-launch reset.
  2. **Fixed Broken Lobby-to-Game Van Teleport (`ServerScriptService.Server.Services.PartyService`):**
     - **Root Cause:** `PartyService:LaunchCrew` previously called deprecated `TeleportService:ReserveServer` + `TeleportService:TeleportToPrivateServer(DELIVERY_PLACE_ID, accessCode, crew, false, nil, options)`, which threw `argument #4 expects a string, but boolean was passed` (`spawnName` expects `string?`, not `false`, and `TeleportToPrivateServer` doesn't accept `TeleportOptions` as arg #6) and failed to teleport crews into `"The game part"` (`placeId: 93445054108906`).
     - **Fix:** Replaced with `TeleportService:TeleportAsync(DELIVERY_PLACE_ID, activeCrew, options)` using `options.ReservedServerId = HttpService:GenerateGUID(false)` and `options:SetTeleportData(tpPayload)` (`PartyCode`, `HostUserId`, `Difficulty`, `BayIndex`, `CrewLoadouts`), added a 2-attempt retry + live player filtering after `DataService:FlushPlayer`, and connected `TeleportService.TeleportInitFailed` to unlock parties and notify players on failures.
- **Verification (`Edit` & `Play Solo` on `THE horror driving game`, `placeId: 124598324996118`):**
  - Edit-mode `loadstring` syntax checks passed for both `HubLobbyService` and `PartyService`.
  - Play Solo verified `BloodRust`, `MidnightBlack`, and `HazardYellow` skins each paint all `15/15` exterior body panels (including `Cab.FrontBlock` & `Cargo` walls/roof) while leaving `10/10` trim/hardware parts untouched, and `LeaveBay` restores `15/15` panels cleanly to `RGB(38, 46, 60)` (`0` white parts) plus bone skull & stock horn.
  - Play Solo `HostStartNow` (`>> START SHIFT <<`) ran the 5s launch countdown (`headlights Neon`, `RearDoors` closing) and **successfully teleported the player directly into `"The game part"` (`placeId: 93445054108906`)** with `StartArea = true`, `DeliveryVan = true`, and full `TeleportData` (`Difficulty`, `PartyCode`, `BayIndex`, `HostUserId`, `CrewLoadouts`), with **`0` console errors or warnings**. Studio returned cleanly to `Edit` mode.
- **Studio Paths Modified:** `ServerScriptService.Server.Services.HubLobbyService`, `ServerScriptService.Server.Services.PartyService`.
- **Repository Files Modified:** `LESSONS.md`, `DEVLOG.md`.
- **Next Steps / Known Issues:** Commit open script Drafts (`HubLobbyService`, `PartyService`) in Studio's **Drafts** widget and **Save / Publish** `THE horror driving game`.

## 2026-11-25 — Antigravity — Enlarge `BayHUD` Text, Remove `PixelLobby_` UI Prefixes & Add Store Promo Codes (`THE horror driving game`)
- **Summary of Changes:**
  1. **Larger `BayHUD` Typography & Vertical Layout (`StarterGui.BayHUD.BayPanel`):**
     - Expanded `HeaderBar`, `StatusBanner`, `CrewRoster`, `HostControlsRow`, and `ActionRow` to fill `Y = 0.03..0.945`, trimmed excessive vertical `UIPadding` (`0.28–0.33` -> `0.10`), and enforced `TextScaled = true` across all `BayPanel` labels.
  2. **Stripped `PixelLobby_` Prefix from All 10 Lobby `ScreenGui`s:**
     - Renamed `TopBar`, `Garage`, `Items`, `Emotes`, `Dossier`, `DailyLogin`, `BayHUD`, `Settlement`, `Settings`, and `Notification` in `StarterGui` and updated all references across `HubLobbyController`, `SettingsController`, `CurrencyController`, `NotificationController`, `LobbyPlayerController`, `DailyLoginController`, and `UITheme` (`0` leftover `PixelLobby_` matches).
  3. **16-Bit Pixel Art Promo Codes System (`CodeDefs`, `NetDefs`, `DataService`, `HubLobbyService`, `SettingsController`, `StarterGui.Settings`):**
     - Created `ReplicatedStorage.Shared.CodeDefs` with `DiscordPrompt` (`"JOIN THE DISCORD SERVER TO FIND MORE CODES!"`), `NextLikesPrompt` (`"NEXT CODE AT 1,000 LIKES!"`), and starter codes (`RELEASE` `+$250 CR`, `GRAVEYARD` `+$100 CR & +1 Revive`, `PARALLAX` `+$150 CR`).
     - Added `RedeemedCodes` persistence in `DataService`, `DataService:RedeemCode`, `HubAction("RedeemCode")`, and `NetDefs.CodeResult`.
     - Built a 16-bit Pixel CRT `CodesSection` (`Frame_Card_Dark`, `Tile_DitherHeader_Amber`, `Badge_Tag`, `Icon_PDA`, `Frame_Card_Locked`, `Btn_Primary_Amber`, `Arcade`/`Code` fonts) at the top of `StarterGui.Settings.ModalRoot.SupplyScroll` (`LayoutOrder = 0`) and wired live validation/redemption in `SettingsController`.
- **Verification (`Edit` & `Play Solo` on `THE horror driving game`, `placeId: 124598324996118`):**
  - Edit-mode `script_grep` confirmed `0` `"PixelLobby_"` matches; `loadstring` syntax checks passed on all `11` touched/created scripts; Edit `screen_capture` (`BayHUD_Enlarged_Preview`, `Store_Codes_Preview`) verified crisp enlarged `BayHUD` text and the pixel-art `>> PROMO CODES` card inside the Store tab.
  - Play Solo verified all `10` renamed `ScreenGui`s present in `PlayerGui`, `68/68` preloaded assets (`0` failed), `"BADCODE123"` rejected, `"RELEASE"` redeemed (`+$250 CR`), duplicate `"RELEASE"` blocked, and `0` console errors/warnings. Studio returned cleanly to `Edit` mode.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Shared.{CodeDefs,NetDefs,UITheme}`, `ServerScriptService.Server.Services.{DataService,HubLobbyService}`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{SettingsController,HubLobbyController,CurrencyController,NotificationController,LobbyPlayerController,DailyLoginController}`, `StarterGui.{TopBar,Garage,Items,Emotes,Dossier,DailyLogin,BayHUD,Settlement,Settings,Notification}`.
- **New Dependencies:** Remote `CodeResult`; Profile field `Clockwork_Acc_v1.RedeemedCodes`.
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **Next Steps / Known Issues:** Commit open script Drafts in Studio's **Drafts** widget and **Save / Publish** `THE horror driving game`.

## 2026-11-25 — Antigravity — First-5-Minutes Onboarding, UX, Retention & Technical Polish (`THE horror driving game` & `The game part`)
- **Summary of Changes (Tax rates/formulas in `TaxConfig`/`TaxService` left 100% untouched per user request):**
  1. **Lobby Onboarding, Bay Camera & Starter Stipend (`THE horror driving game`, `placeId: 124598324996118`):**
     - Added 16-bit Pixel CRT `StarterGui.TopBar.LobbyObjectiveBanner` (`>> STEP INTO AN AMBER VAN BAY (01-03) TO START A SHIFT <<`) wired in `HubLobbyController` to show on spawn and hide cleanly when any modal opens or when seated in a Departure Bay; reset Edit-mode `GarageBtn` highlight to `Btn_Secondary_Dark` and hid `BayHUD...MemberRowTemplate`.
     - Added `LobbyBayShowcaseCam` in `HubLobbyController` when `InBay == true` to frame `DepartureVan` from an unobstructed exterior 3/4 street angle (`vanCF * CFrame.new(16, 7.2, 26)`) instead of trapping the 3rd-person camera behind the cab bulkhead, restoring `CameraType = Custom` on leave.
     - Set `DataService` `ACCOUNT_TEMPLATE.LobbyCurrency = 150` across both places so brand-new accounts can try Lobby shops on visit #1.
  2. **Main Game Spawn, Boarding, Controls & Dead-Prompt Fixes (`The game part`, `placeId: 93445054108906`):**
     - Rotated `Workspace.SpawnLocation` 180° (`LookVector = (0, 0, +1)`) so players spawn facing `DeliveryVan`, `DeliveryChute`, and `PersonalUpgradeStation`.
     - Disabled the 3 unimplemented `PersonalUpgradeStation` prompts (`WeaponPromptAnchor`, `StaminaPromptAnchor`, `GearPromptAnchor`, removing `"ShopPrompt"` tags) while leaving `TerminalScreen` and `DepotVendingPrompt` active.
     - Widened `DeliveryVan` cab door & seat `MaxActivationDistance` (`5.5 -> 8.5`), widened `PackageService` `PickupBoxPrompt` (`10 -> 15`), shrunk `ChunkBuilder` `RefuelPrompt` (`18 -> 10` free depot / `14` roadside) so it stops stealing `[E]` from `DoorHandleL`, guarded `[F]` in `FlashlightController` near cab seats/`SeatPrompt`, aligned cab camera forward on `enterVanCamera`, expanded `VanSeatHint` to show `[L] LIGHTS | [H] HORN | [R] WINDOW | [F] RADIO | [V] CAM | [C] SEAT | [ALT] BACK`, and allowed `VanImmersionController` `CargoHopInPrompt` (`[E] CLIMB INTO CARGO BAY`) while parked or moving using pixel styling.
  3. **Fairer Shift #1 Pacing, Tutorial, Stare Counterplay & First-Shift Bonus (`ShiftService`, `ShiftController`, `WristMenuController`, `StareMonsterController`, `DataService`):**
     - Paused `VanDrive` fuel drain during `Prep` / idle (`flatSpd < 1.5`), held Shift road `timeRemaining` until `hasVanDepartedDepot == true`, relaxed warehouse Purge timers (`85s`/`110s` on Shift #1, `45s`/`65s` on Shift #2+, paused while driving out at `flatSpd > 5.0`), lowered Shift #1 Quota to `$200` (2/3 stops), added a one-time `+$150 CR` `FirstShift` lobby credit bonus (`DataService:GrantBonusCredits`), updated `DispatchPA` / `ObjectiveText` / `WristMenuController` `TutorialOverlay` (`[F] Radio`, `[R] Window`, opaque backdrop, chute steps) + added `DispatchPABanner` `UIPadding`, and added a 16-bit Pixel CRT `StareAlertBanner` in `StareMonsterController`.
  4. **Console & Cross-Place Fixes (`LegacyCharacterFix`, `FlashlightController`, `NetDefs`, `VanController`, `CosmeticDefs`):**
     - Preserved `AbilityManagerActor` with an empty `Abilities` folder in `LegacyCharacterFix` (eliminating `WaitForChild("Abilities")` infinite yield warnings), throttled `FlashlightAim` (`>= 0.08s`, `NetDefs` `MinInterval = 0.04`, `RateLimitPerSec = 20`) & `VanImpact` (`>= 0.22s`), and synced `PhosphorGreen` & `AshenSlate` into Main Game `CosmeticDefs`.
- **Verification:**
  - `loadstring` passed on all modified Lobby (`2`) and Main Game (`14`) scripts.
  - **Lobby Play Solo (`60ece138-7eff-4a7c-9014-a6cf1714215d`):** Verified `68/68` preloaded assets (`0` console errors), `LobbyObjectiveBanner` hiding on modal/`Bay_01` entry and restoring on `LeaveBtn`, and clean exterior `LobbyBayShowcaseCam` framing (`Lobby_BayCam_Fixed`, `Lobby_AfterLeave_Fixed`).
  - **Main Game Play Solo (`d5910e9f-5b9e-4dfb-9755-ad681c3164b0`):** Verified `97/97` preloaded assets (`0` `AbilityManagerActor` warnings, `0` `FlashlightAim`/`VanImpact` AntiExploit violations), spawn facing depot (`Look=(0,0,1)`), dead prompts disabled, `RefuelPrompt=10`, `$200` Shift #1 quota, opaque `[M]` tutorial text, clean `[E]`->`[F]` boarding without flashlight clash, `VanFuel=100`, forward cab camera (`CamLook=(1,0,0)`), timer hold (`04:15->04:15`) inside depot, and `StareAlertBanner` (`StareMonster`). Returned both Studios cleanly to `Edit` mode.
- **Studio Paths Modified:**
  - Lobby: `ServerScriptService.Server.Services.DataService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.HubLobbyController`, `StarterGui.{TopBar,BayHUD}`.
  - Main Game: `ServerScriptService.LegacyCharacterFix`, `ServerScriptService.Server.Services.{DataService,PackageService,ShiftService}`, `ServerStorage.Modules.ChunkBuilder`, `ReplicatedStorage.Shared.{NetDefs,CosmeticDefs}`, `Workspace.DeliveryVan.VanDrive`, `Workspace.SpawnLocation`, `Workspace.StartArea.PersonalUpgradeStation`, `Workspace.StartArea.DepotFuelPump`, `StarterGui.PixelGame_ShiftHUD.DispatchPABanner`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{FlashlightController,VanController,VanImmersionController,ShiftController,WristMenuController,StareMonsterController}`.
- **Repository Files Modified:** `GAME_DESIGN.md`, `DEVLOG.md`.
- **Next Steps / Known Issues:** Commit open script Drafts in Roblox Studio's **Drafts** widget and **Save / Publish** both places (`THE horror driving game` and `The game part`).

## 2026-11-25 — Antigravity (Riplatki) — Fix Chaser Sinking Underground After Eating Van (`ChaseMonsterController`)
- **Root Cause:** When `ChaseMonster:_setVanSwallowedCollision(van, true)` swallows `DeliveryVan`, it stashes the van 160 studs below the road (`Y ≈ -150`). `ChaseMonsterController` previously raycasted from `chCF.Position.Y + 18` and fell back to `chCF.Position.Y - 3.0`, pulling `c.smoothGroundY` and the Chaser 150+ studs underground during `HuntingPlayers`.
- **Fix (`ChaseMonsterController`):** Guarded `refY` in `stepChaserRender` whenever `VanSwallowed == true`, `isHuntingPlayers`, or `chCF.Position.Y < -30` to use `c.smoothWorldPos.Y`, `ChaseDevourAnchor.Position.Y`, `HumanoidRootPart.Position.Y`, or `c.smoothGroundY` (never the stashed van Y), with a `-65` raycast and safe above-ground fallback.
- **Verification:** `loadstring` passed; Play Solo (`chasemonster ram` -> `VanSwallowed = true`, `vanY = -149.8`, `ChaseState = "HuntingPlayers"`) verified all `136` visible Chaser parts stayed above the road (`minY = 1.58`, `maxY = 52.35`) with `0` game errors in console.
- **Studio Paths Modified:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController`.

## 2026-11-25 — Antigravity (Riplatki) — Bento Shop UI Redesign & Stash Quest Board (`THE horror driving game`)
- **Shop UI Redesign (`StarterGui.Settings`, `SettingsController`):**
  - Added `StoreTabsBar` with 5 category jump-tabs (`ALL`, `FEATURED`, `BUNDLES`, `CREDITS`, `CODES`) that smoothly tween `SupplyScroll.CanvasPosition` to each section and auto-highlight the active section on scroll.
  - Rebuilt `SupplyScroll` into a structured 16-bit Pixel CRT Bento grid:
    - `Section_Featured`: Big left Hero card (`REINFORCED HAZARD SUIT`, `★ MOST BOUGHT`), 3 stacked middle cards, and 2 stacked right cards.
    - `Section_Bundles`: 3 stacked left cards, big center Hero card (`+3 STORED REVIVES`, `★ BEST VALUE`), and 3 stacked right cards.
    - `Section_Credits`: 3 bottom cards with a wider featured `+$1,250 CREDITS CRATE` card on the right, followed by `CodesSection`.
  - Updated `SettingsController:RefreshSupplyStore()` to hydrate all Bento cards live from `GamepassCatalog`/`ProductCatalog` + `GP_*` ownership attributes without duplicating click connections.
- **Stash Quest Board (`DepotBoard_DailyLogin`):**
  - Safely moved `Workspace.LobbyMap.LotProps.DepotBoard_DailyLogin` into `ServerStorage.StashedWIP` (preserving `OriginalParentPath` and `OriginalCFrame` attributes for future updates, without deleting it).
- **Verification:** `loadstring` passed on `SettingsController`; Play Solo verified `DepotBoard_DailyLogin` absent from Workspace and preserved in `ServerStorage.StashedWIP`, `STORE` modal opened cleanly with live Robux prices and `OWNED` states, `BUNDLES` and `CODES` jump-tabs scrolled smoothly to each section, and `0` game errors in console.
- **Studio Paths Modified:** `StarterGui.Settings`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.SettingsController`, `ServerStorage.StashedWIP.DepotBoard_DailyLogin`.

## 2026-11-25 — Antigravity (Riplatki) — 20-Item Gameplay, Physics, UI & Lobby Polish Batch (`Graveyard Express` & `The game part`)
- **Lobby (`Graveyard Express`, `placeId: 124598324996118`, saved `v169`):**
  - **4-Slot Live Avatar Emote Wheel (`StarterGui.Emotes`, `HubLobbyController`, `LobbyPlayerController`, `DataService`, `HubLobbyService`):** Replaced the old emote button/modal with `[B]` 4-Slot Live Avatar Emote Wheel (`ViewportFrame` + runtime `Camera` + `SolveEmotePoseForRig`), center `EDIT SLOTS` modal (`SetEmoteWheelSlot`), and Shop `Section_Emotes`.
  - **Merged `CREDITS & CODES` Shop Tab (`StarterGui.Settings`, `SettingsController`):** Rebuilt `StoreTabsBar` to 5 tabs (`ALL`, `FEATURED`, `BUNDLES`, `EMOTES`, `CREDITS & CODES`).
  - **Lobby Collisions, Honk Removal, Custom Animate & Van Sync:** Enabled `CanCollide` on `2,652` solid parts + `31` invisible box colliders in `LobbyMap.Colliders`; removed honk sounds (`LobbyAtmosphereController`, `HubLobbyService`); synced `The game part` custom `Animate` + updated `DeliveryVan` detail parts (`3,192` parts) onto `ShowcaseVan` and `Bay_01..03.DepartureVan`.
  - **Dev Max Players Button (`TopBar.NavButtons.DevMaxBtn`, `HubLobbyController`, `HubLobbyService`):** Cycles `maxCrewSize` (`4 -> 6 -> 8 -> 12`) for devs/admins.
- **Main Game (`The game part`, `placeId: 93445054108906`):**
  - **Live Quota UI & Return Chute Lost-Package Report (`ShiftService`):** Updated `getStateSnapshot()` to report `QuotaEarned = quotaCycleEarned + shiftEarnedThisShift` live during deliveries; updated `MissedPackagesChute` to detect, write off, and notify when missed packages fell out of the van on the road and couldn't be found.
  - **Chaser Respawn, 4-Revive Cap & Crew Restart Voting (`DeathService`, `MonsterService`, `DeathScreenController`):** Blocked respawning when `VanSwallowed == true`, capped revives at `4` per run, fixed `VoteRestart` so 1 player (even dev or swallowed van) cannot force-restart the crew, and cleanly reset Chaser on normal respawn.
  - **Equipped Van Skins (`DataService`):** Updated `applyVanCosmeticsFromData` to recolor exterior `SmoothPlastic` panels across `Cab`, `Cargo`, `SlidingDoor`, `RearDoors`, and `Body` while preserving glass/lights/trim/interior.
  - **Runtime Studio Reference Cleanup (`ServerScriptService.RuntimeStudioCleanup`):** Deletes `Baseplate`, `MonsterModels`, `MapModels`, `TrafficSedan`, `Drawing`, and unnamed Studio models on player join while keeping them intact in Edit mode.
  - **Smooth River Bank Slopes (`ChunkBuilder`):** Replaced vertical-wall `RiverBank` `Part`s with gentle `WedgePart` ramps (~8° slope) on both `BridgeWaterChannel` and `BridgeRiverExtension`.
  - **Van Physics & Rear Exit (`Workspace.DeliveryVan.VanDrive`):** Preserved heavy `Chassis` density (`>= 8.0`) with `Elasticity = 0, ElasticityWeight = 100` across van parts to stop player pushing, light-tap flings, and roof flings; centered rear seat `exitCF` in the cargo aisle with delayed un-ghosting (`0.15s`) so exiting from the back no longer hops the van.
  - **Phantom Semi & Creepie Crawlies (`PhantomSemiMonster`, `CreepyCrawlieMonster`, `CreepyCrawlieController`):** Slowed `PhantomSemiMonster` (`ApproachSpeed = 62`) and required actual collision (`latOff <= 11.5` at `ImpactDist <= 14`) instead of stalling on ditch swerves; gated `CreepyCrawlieController` limb pulling on `IsAttacking` + `PlatformStand` and cleared grab attributes when struggles end.
  - **Forced Monster Look-At Toggle (`WristMenuController`, `WindowMonsterController`, `DoorMonsterController`, `DataService`):** Added `MONSTER LOOK-AT` toggle (`SettingForceMonsterLook`) in Wrist Settings.
  - **Chaser UI Overhaul & Emote Wheel Port (`ChaseMonsterController`, `NetDefs`, `LobbyEmoteDefs`, `EmoteService`, `EmoteController`):** Restyled `ChaseBanner` into 16-bit Pixel CRT layout with zero overlap and ported `[B]` 4-Slot Live Avatar Emote Wheel + server replication.
- **Verification:** `loadstring` passed on all `21` modified/created scripts in `The game part`; Play Solo verified `0` script errors, `RuntimeStudioCleanup` removed `Baseplate`/`MonsterModels`/`MapModels`/`TrafficSedan` at runtime, `DeliveryVan.PrimaryPart` (`Mass = 1546.7`, `Elasticity = 0.00`), and `97/97` preloaded assets.

## 2026-11-26 — Antigravity (Riplatki) — Add The Wulver (Rare Passive River-Sanctuary Entity) (`The game part`)
- **Detailed Model & Sanctuary (`ReplicatedStorage.Assets.Monsters.Monster12_Wulver`, 137 parts):**
  - Built the brown-furred, wolf-headed humanoid seated on his mossy rock (*Wulver's Stane*) with pointed ears, snout, dangling pink tongue, glowing amber eyes, clawed hands, bent curved wooden fishing pole + `Beam` line + floating bobber, and 3 caught coalfish beside him.
  - Built a medium-sized moonlit forest fishing pond (`PondBed_Main`, `PondWater_Main`, `WaterRipple_1..3`, 22 mossy shore rocks, reeds & cattails) and a stone-ringed **Campfire** with flickering `CampfireLight`, crackling `Sound`, `EmberSparks`, and a tall skyward `CampfireSmoke` column visible from the highway when looking up above the treeline.
- **Rare 1-in-10 River Spawning & Passive Sanctuary (`WulverMonster`, `MonsterService`, `ForestHunter`, `CreepyCrawlieMonster`, `FogMonster`):**
  - Rolls **once per shift at 1-in-10 (10%) odds** and spawns deep in the forest along procedural rivers (`BridgeRiverExtension` / offset from `BridgeWaterChannel`), unlocking the `Wulver` (`PASSIVE`) Bestiary entry on approach.
  - Creates a **95-stud safe sanctuary radius** (`WulverSanctuaryPos` / `WulverSanctuaryRadius`) that suppresses `ForestHunter` (including forcing active encounters to retreat), `CreepyCrawlieMonster`, and `FogMonster`.
- **Client Ambient Animation & Dev Command (`WulverController`, `ControllerList`, `BestiaryDefs`, `Cmdr.Commands.wulver`):**
  - Added `WulverController` for campfire light/flame flickering, floating bobber & expanding pond ripples, and peaceful head-tracking toward nearby players; added Cmdr `wulver [spawn|clear]` for dev testing.
- **Verification:** `loadstring` passed on all `10` new/modified scripts; Play Solo verified `0` script errors, `94/94` preloaded assets, `WulverActive = true`, `CampfireSmoke = true`, and `CampfireLight = true`.

## 2026-11-26 — Antigravity (Riplatki) — Wulver Distant 3D Smoke Spheres & Streaming Persistence (`The game part`)
- **Long-Distance Visibility (`Monster12_Wulver`, `WulverController`):**
  - Set `Monster12_Wulver.ModelStreamingMode = Enum.ModelStreamingMode.Persistent` so Roblox Streaming never unloads the Wulver sanctuary at road distances.
  - Added `Campfire.DistantSmokeSpheres` (`14` animated rising/expanding `Part` spheres up to `+195` studs above the treeline) and `Campfire.DistantFireGlow` (`Neon` flickering glow sphere) so the smoke column and faint flickering firelight are clearly visible from the highway.
  - Updated `WulverController` to animate the rising smoke spheres and smoothly fade both the 3D smoke spheres and `DistantFireGlow` to `Transparency = 1.00` as the player approaches (`<= 45` studs), letting the close-up `ParticleEmitter` take over.
- **Verification:** `loadstring` passed; Play Solo verified `PERSIST=true`, `SPHERES=14`, `FAR_SMOKE_T=0.44` / `FAR_GLOW_T=0.57` at road distance, `CLOSE_SMOKE_T=1.00` / `CLOSE_GLOW_T=1.00` up close, and `0` script errors.

## 2026-11-26 — Antigravity (Riplatki) — Fix Wulver Lake Height, Sanctuary Tree Clearing & River Bank Slopes (`The game part`)
- **Wulver Ground Snapping & Tree Clearing (`WulverMonster`, `ChunkBuilder`):**
  - Added `findGroundYAt(x, z)` raycasting against procedural ground slabs (`GROUND_TOP_Y = 0.86` + forest offset) and pivoted `WulverSanctuary` at `groundY + 0.65` (accounting for `SanctuaryAnchor` local `Y = 0.5`) so the pond water sits cleanly above the grass (`WATER_Y = 1.06`).
  - Added `clearTreesInSanctuary` in `WulverMonster` and a `34`-stud `WulverSanctuaryPos` exclusion check inside `ChunkBuilder`'s `isClear` so trees, bushes, and props never spawn inside Wulver's lake or on him.
- **River Bank Slopes (`ChunkBuilder`):**
  - Moved `RiverBank` `WedgePart` ramps in `BridgeWaterChannel` and `BridgeRiverExtension` from `sideZ = ±36` (which was buried inside `GrassGroundNorth`/`South`) to `sideZ = ±18` with `Size.Z = 16`, spanning `Z = ±10..±26` seamlessly from `RiverBed` up to `GROUND_TOP_Y`.
- **Verification:** `loadstring` passed; Play Solo verified `WATER_Y = 1.06`, `TREES_IN_30 = 0`, `RIVER_WEDGES = 12 (SPAN16 = 12)`, and `0` script errors.

## 2026-11-26 — Antigravity (Riplatki) — Wulver Fog-Piercing Smoke & Firelight Beacons (`The game part`)
- **Long-Distance Fog-Piercing Visibility (`Monster12_Wulver`, `WulverMonster`, `WulverController`):**
  - Tuned `WulverMonster`'s river spawn offset (`110..195` studs along `BridgeRiverExtension`, `130` studs fallback on `BridgeWaterChannel`) so he stays deep in the forest along the river while remaining within sightline of the highway.
  - Added `LightInfluence = 0` `SmokeBillboard`s on all `14` `DistantSmokeSpheres` (`MaxDistance = 450`, `Neon` soft grey) and `FireGlowBillboard` on `DistantFireGlow` (`MaxDistance = 360`) so the rising smoke plume above the trees and flickering campfire glow pierce `Lighting.FogEnd = 185` while still being occluded by foreground trees.
  - Updated `WulverController` to animate, flicker, and fade out both billboards cleanly when within `45` studs.
- **Verification:** `loadstring` passed; Play Solo verified spawn at `(164, 0, -550)`, `FAR_SMOKE_BB=true`, `FAR_FIRE_BB=true`, `CLOSE_SMOKE_BB=false`, `CLOSE_FIRE_BB=false`, and `0` script errors.

## 2026-11-26 — Antigravity (Riplatki) — Deeper Forests, Deep-Forest Wulver Spawn & AlwaysOnTop Highlight Beacons (`The game part`)
- **Deeper Forests & Deep-Forest River Spawning (`ChunkBuilder`, `WulverMonster`):**
  - Expanded `ChunkBuilder.FOREST_BORDER_RADIUS` from `4` (400 studs) to `6` (600 studs deep on every side of the road) and extended river carving (`math.abs(rel.X) <= 650`) into the deeper forest.
  - Updated `WulverMonster` (`findRiverSpawnCFrame`) to spawn specifically deep in the forest along procedural rivers (`240..520` studs off-road, `300` studs fallback on `BridgeWaterChannel`).
- **`AlwaysOnTop` Highlight Beacons (`Monster12_Wulver`, `WulverController`):**
  - Replaced distant billboards with `Highlight` (`DepthMode = Enum.HighlightDepthMode.AlwaysOnTop`) on `DistantSmokeSpheres` (`SmokeHighlight`) and `DistantFireGlow` (`FireGlowHighlight`) so the rising smoke column and flickering campfire light cut straight through night fog at any distance, and fade/disable cleanly (`Enabled = false`) once within `45..55` studs.
- **Verification:** `loadstring` passed; Play Solo verified `FOREST_RAD=6`, spawn at `(-346, 0, -1650)`, `FAR_SMOKE_HL=true`, `FAR_FIRE_HL=true`, `CLOSE_SMOKE_HL=false`, `CLOSE_FIRE_HL=false`, and `0` script errors.

## 2026-11-26 — Antigravity (Riplatki) — Terraria-Style Guiding Firefly for The Wulver (`The game part`)
- **Guiding Firefly (`WulverController`, `WulverMonster`):**
  - Added a Terraria-inspired glowing golden firefly (`WulverGuidingFirefly`) driven by `Workspace` attributes (`WulverActive`, `WulverSanctuaryPos`) so it works at any distance regardless of fog or StreamingEnabled.
  - Features a glowing `Neon` body & pulsing halo, rapidly flapping wings, warm `PointLight`, golden `Trail`, `FairyDust` sparkles, and subtle attention chimes.
  - **4-State Guiding AI:** Buzzes around the player (or in front of the van windshield while driving) and darts toward The Wulver to get attention (`Circling`), flies 16–20 studs ahead along the route once followed (`Leading`), pauses/re-circles if the player falls behind (`Waiting`), and peacefully orbits The Wulver's campfire pond on arrival (`Arrived`).
  - Updated `WulverMonster` (`findRiverSpawnCFrame`) to prefer deep-forest rivers closer to `DeliveryVan` so the trek is reachable.
- **Verification:** `loadstring` passed (`WULVER_MON_SYNTAX_OK`, `FIREFLY_CTRL_SYNTAX_OK`); Play Solo verified `FF_IN_WS=true`, `distFromPlayer=20.1`, spawn at `(-451, 0, -370)`, and `0` script errors.

## 2026-11-26 — Antigravity — Combat System & Blender 5.3 PBR Arsenal (`The game part`)
- **8 Seamless Blender 5.3 PBR Weapons & Gear (`P.A.R.A.L.L.A.X\CombatWeapons\GraveyardExpress_CombatWeapons.blend` -> `ReplicatedStorage.Assets.Weapons`):**
  - Sculpted, UV-atlas PBR textured (`Albedo` + `Roughness` + `Normal`), visually QA-verified (`Preview_CombatWeapons_QA_Grid.png`), and uploaded `Flintlock`, `Glock`, `Shotgun`, `Rifle`, `Sniper`, `Crowbar`, `Flare`, and `BearTrap` with articulated `Motor6D` joints (`HammerJoint`, `FrizzenJoint`, `SlideJoint`, `PumpJoint`, `BoltJoint`, `MagJoint`, `ShellJoint`, `CapJoint`, `JawLJoint`, `JawRJoint`) and Armory display racks on `PersonalUpgradeStation`.
- **2-Slot Loadout, Paid Ammo, Armory UI & Flashlight Trade-Off (`WeaponDefs`, `NetDefs`, `CombatService`, `FlashlightService`, `CombatShopController`, `PixelGame_Armory`, `PixelGame_Hotbar`):**
  - Added `CombatService` enforcing 2 carried weapons, Team-first/Personal-fallback cash purchases (`ShopId = "Weapons"` & `"Gear"`), limited paid ammo, burning `RoadFlare` props, and snapping reusable `BearTrap` props.
  - Expanded `PixelGame_Hotbar` to 6 slots (`[5]`/`[6]` Weapons, `[Q]` quick-swap) and wired `FlashlightService:ForceStowForWeapon` so holding a weapon takes a hand away from your flashlight.
- **Procedural Animations, Verified ProSoundEffects Audio, Aim Assist & Monster Weaknesses (`CombatController`, `PixelGame_CombatHUD`, `MonsterService`, `ForestHunter`, `PorchMonster`, `CreepyCrawlieMonster`):**
  - Built 1st-person viewmodel & 3rd-person shoulder aiming, mechanical `Motor6D` bolt/pump/slide/hammer animations, 4.5x CRT Sniper scope, layered `ProSoundEffects` audio (21 preloaded clips, zero pitched oofs), 3-value contrast muzzle flashes/tracers, and mobile/console aim assist (`8.5 deg` camera pull + `2.6 deg` ray magnetism).
  - Wired `MonsterService:ApplyCombatHit`, `ReportGunshotNoise`, `ReportActiveFlares`, `CheckBearTrapTriggers`, unkillable `ChaseMonster`/`PhantomSemi`/`FogMonster`/`StareMonster` immunity, weak-point counterplay, and late-shift toughness/speed scaling.
- **Verification:** `loadstring` passed across all new/modified scripts (`0` errors); Play Solo verified `0` console errors and `94/94` preloaded assets.

## 2026-11-26 — Antigravity — Armory Purchase & 6-Slot Hotbar Fix (`The game part`)
- **Armory & Gear Shop Fixes (`PersonalUpgradeStation`, `CombatService`, `CombatShopController`, `PixelGame_Armory`):**
  - Enabled and tagged `WeaponPromptAnchor.ProximityPrompt` (`ShopId = "Weapons"`) and `GearPromptAnchor.ProximityPrompt` (`ShopId = "Gear"`) with `"ShopPrompt"` so `ShopService` hooks them and opens `PixelGame_Armory`.
  - Switched `CombatService` from raw `shopRf.OnServerInvoke` to `Net:On("CombatShopAction", handleShopAction)` so `Net`'s `RemoteFunction` dispatcher routes shop calls cleanly, and expanded `isNearArmory` (`<= 38` studs from station pivot or either prompt anchor).
  - Enabled `Modal = true` across all `PixelGame_Armory` static and generated `BuyBtn` `GuiButton`s so the mouse cursor unlocks cleanly in `LockFirstPerson`, and added visible error feedback in `CombatShopController`.
- **6-Slot Hotbar Fix (`StarterGui.PixelGame_Hotbar`, `HotbarController`):**
  - Resized `Slot_1..Slot_6` to `UDim2.new(0.156, 0, 1, 0)` with `UIListLayout.Padding = UDim.new(0.012, 0)` inside `HotbarRoot` (`744x76`) so all 6 slots sit flush without overflowing.
  - Fixed `Slot_5` and `Slot_6` `KeyBind` labels (`5` / `6`) and wired dynamic `AssetCatalog` icons (`Icon_Bolt`, `Icon_Flare`, `Icon_Wrench`).
- **Verification:** Play Solo verified `WeaponsEnabled = true`, `GearEnabled = true`, `GetState` + `BuyItem` (`Flintlock`, `Crowbar`) + `BuyAmmo` all returned `Success = true` from Client, `15/15` Armory buttons had `Modal = true`, all 6 Hotbar slots rendered in-bounds (`W = 111.4`), and `0` console errors.

## 2026-11-26 — Antigravity — Bio-Salvage: Bodies, Parts & Selling (`The game part`)
- **Blender 5.3 PBR Assets & Depot Morgue Station (`P.A.R.A.L.L.A.X\BioSalvage\` -> `ReplicatedStorage.Assets.BioSalvage` & `StartArea.BioSalvageStation`):**
  - Sculpted, UV-baked (`BioSalvage_Albedo.png` / `Roughness` / `Normal`), QA-rendered (`Preview_BioSalvage_QA_Grid.png`), and uploaded 7 seamless models: `BioSalvageStation` (animated `WeighPan`, `GrinderRollerL`/`GrinderRollerR`, `MonitorHousing` with live `BioMonitorGui`), `CorpseHarness`, and 5 collectible rarity parts (`Part_SeveredClaw`, `Part_JaggedFang`, `Part_OcularGlobe`, `Part_ChitinCarapace`, `Part_WendigoAntler`).
- **Kill Corpses, Wound Part Drops & Van Cargo Storage (`BioSalvageDefs`, `BioSalvageService`, `MonsterService`, `CreepyCrawlieMonster`, `ForestHunter`, `PorchMonster`, `CargoMonster`, `DoorMonster`, `WindowMonster`, `GremlinMonster`):**
  - Lethal hits now spawn persistent 3D corpses graded by kill cleanliness (`Surgical 1.45x`, `Standard 1.0x`, `Mangled 0.72x`); non-lethal repels, retreats, and `ChaseMonster` eye-staggers shear off physics-dropped parts across 4 rarities (`Common`, `Uncommon`, `Rare`, `Abyssal`) recorded persistently in `DataService.SpecimenCollection`.
  - Carrying a corpse slows movement (`CorpseSpeedMult`), blocks sprinting (`SprintService` / `SprintController`), and physically drops the player's `Flashlight` on the ground (`FlashlightService:DropFlashlightToWorld`). Up to `4` corpses can be stowed inside `DeliveryVan.Cargo` (`VanCargo.IsInsideCargo`), slowing rot (`165s` -> `275s`).
  - Rotting corpses (`Fresh` -> `Bloated` -> `Putrid` -> `Liquefying`) raise the **Neuro-Fear Meter**, emit blood-pheromone scent that lures monsters (`MonsterService:ReportPheromoneScent`), and despawn at `0%` freshness.
  - Selling enforces per-species diminishing returns (`100% -> 75% -> 50% -> 25%`) and a scaling Daily Cap (`$650 + $100/shift`).
- **Full-Body 6-Joint R6 Animations, VFX & Terminal UI (`BioSalvageController`, `PixelGame_BioSalvage`):**
  - Authored multi-joint `Motor6D` R6 animations (`HeavePickup`, `EncumberedCarry`, `CorpseHurl`, `PartHarvest`), death collapse/twitch + rot tinting + carrion flies/mist + hydraulic grinder VFX, pulsing `FearVignette` + heartbeat, and `PixelGame_BioSalvage` terminal & codex (`Modal = true` on all buttons).
- **Verification:** `loadstring` passed on all new/modified scripts; Play Solo verified `BioSalvageStation` (`WeighPrompt`, `TerminalPrompt`, `BioMonitorGui`, `ShopPrompt` tag), `BioSalvageAction:InvokeServer("GetState")`, `7/7` assets, `Modal = true` on all `PixelGame_BioSalvage` buttons, and `0` game script errors.

## 2026-11-26 — Antigravity — Bio-Salvage Ragdoll Deaths, Shotgun Knockback, Waist-Only R6 Carry & Shredder V2 (`The game part`)
- **Industrial Bone-Shredder V2 (`P.A.R.A.L.L.A.X\BioSalvage\rebuild_shredder_v2.py` -> `Workspace.StartArea.BioSalvageStation`):**
  - Rebuilt the Bio-Salvage Station in Blender 5.3 with an open flared V-hopper, exposed interlocking serrated ripper drums (`GrinderRollerL`, `GrinderRollerR`), hydraulically tilting feed cradle (`WeighPan`), twin exhaust stacks, bio-slurry vat, and boom-mounted CRT monitor (`Preview_Shredder_V2_QA.png`).
  - Upgraded `BioSalvageController` (`playGrindStationFX`) to tilt `WeighPan` `48°` around its hopper-lip hinge, counter-spin both serrated drums, and shred corpses into blood/bone particle bursts.
- **Articulated `BallSocketConstraint` Ragdoll Corpses & Shotgun Knockback (`BioSalvageService`, `MonsterService`, `CreepyCrawlieMonster`):**
  - Fixed `PivotTo` ordering so corpses always spawn visibly at the exact monster death location at real monster scale, and added lethal corpse spawns for `CargoMonster`, `DoorMonster`, and `WindowMonster` as well as `ForestHunter`, `PorchMonster`, `GremlinMonster`, and `CreepyCrawlie` (hiding the flat squashed mesh on death).
  - Built multi-limb `BallSocketConstraint` ragdolls (`CorpseRagdoll` collision group) with weapon-specific physics impulses: **Shotgun blasts launch ragdolls backward/upward**, Sniper shots snap heads back with knee-buckle collapse, and thrown/dropped corpses re-ragdoll naturally.
- **Waist-Only R6 Upper-Body Animations (`BioSalvageController`):**
  - Rewrote `stepR6BioAnims` to pivot ONLY `Torso`, `Head`, and `Arms` from the waist while applying `W:Inverse() * HipDef` to `Left Hip` & `Right Hip` without touching `Hip.Transform`, keeping normal upright Roblox leg walk animations completely intact.
- **Verification:** Play Solo verified `BallSockets=7`, `ShotgunTravel=24.72 studs`, `GrabRes=true`, `WalkSpeed=8.32`, `TorsoUpY=0.9740`, `RightArmUpY=-0.1490`, `LeftLegUpY=0.9976`, `RightLegUpY=0.9975`, `GrindRes DailyEarned=384`, and `0` game script errors.

## 2026-11-27 — Antigravity — Warehouse Chute Shop Blender 5.3 PBR Remodel & Stocked Shelving (`The game part`)
- **Summary of Changes:**
  - Built a 1024×1024 12-strip industrial PBR atlas (`ChuteShop_Albedo.png`, `ChuteShop_Roughness.png`, `ChuteShop_Normal.png`) and remodeled the entire `ShopUpdateReference` into 3 modular Blender 5.3 collections (`< 3,200` tris/mesh) in `e:\Documents\P.A.R.A.L.L.A.X\ChuteShop\GraveyardExpress_ChuteShop.blend`.
  - Uploaded via `roblox-blender-plugin` to Group `382676491` (`ChuteShop_CoreArchitecture`: `96679229401760`, `ChuteShop_ShelfRackUnit`: `121439831629875`, `ChuteShop_MerchandiseProps`: `131180033413246`), backed up `Workspace.ShopUpdateReference` to `ServerStorage.ShopUpdateReference_Backup`, and assembled `Workspace.StartArea.ChuteShop` (`384` descendants) + `ReplicatedStorage.Assets.ChuteShop`:
    - **`BayBase` & `ControlConsole`:** Service-bay diamond-plate deck with center drainage grate, front ramp, vented R.E.P.O. side curbs, `RunwayLEDs`, and front-right `ControlConsole` featuring separate interactive `ModeSwitchButton` (Buy/Sell lamps), `ConfirmPayButton`, `CheckoutPullLever`, `AIPhoneUnit`, and `$00,000` readout.
    - **`UpperTower`, `DropShroud` & `MonitorsAndAI`:** Hollow I-beam & bolted yellow chute tower with hazard collar, hydraulics, ladder, coiled hoses, telescoping `DropShroudBody` (`RaisedY = 41.96`, `LoweredY = 18.70`), `OuterMonitorFrame`, tilted `InnerAIMonitorAndPhone` + overhead marquee + twin floodlights.
    - **`LeftShelves` & `RightShelves`:** 4 stocked industrial shelving bays (`WeaponsRackBay` with all 8 weapons + ammo crates, `ItemsGearRackBay` with upgraded flashlights/medkits/pepper spray/stamina/batteries, `VanUpgradesRackBay` + `VanHeavyPartsBay` with supercharger crates, nitrous tanks, armor shutters, off-road tires, cargo racks, CCTV, and headlight/horn kits).
- **Studio Paths Modified/Created:** `Workspace.StartArea.ChuteShop`, `ReplicatedStorage.Assets.ChuteShop`, `ServerStorage.ShopUpdateReference_Backup`.
- **New Dependencies:** Attributes `RaisedY`/`LoweredY` on `DropShroudBody`, `ShopItemId`/`Price` on shelf display items.
- **Next Steps / Known Issues:** Wire interactive Buy/Sell chute scripting, `DropShroud` tweening, AI phone voice lines, Bounty Board, and Trophy Wall in a follow-up pass.


## 2026-11-27 — Antigravity — Functional Chute Shop (Lighting, Live Screens, Shelf Pickup, Buy/Sell & Tiered Flashlights) (`The game part`)
- **Summary of Changes:**
  - **Mode-Reactive Lighting & Shelf Illumination:** Upgraded `Workspace.StartArea.ChuteShop` and `ReplicatedStorage.Assets.ChuteShop` with bright `SpotLight`/`PointLight` rigs across the Chute, `ControlConsole`, and all 4 shelving bays (`WeaponsRackBay`, `ItemsGearRackBay`, `VanUpgradesRackBay`, `VanHeavyPartsBay`), shifting dynamically between Warm Amber (`BUY`) and Phosphor Green (`SELL`).
  - **Physical Shelf Pickup, Drop/Throw & Live 4-Screen Appraisal (`ChuteShopDefs`, `ChuteShopService`, `ChuteShopController`, `CarryAnimController`, `ShiftController`, `HotbarController`):** Added `[E]` shelf grabs across all 23 items (`ItemTemplates` cloned & welded in 2-handed carry pose, 1.5s auto-restock blink), `[G]` drop / `[LMB]` toss onto `PaymentPad`, and live itemized `$TOTAL` / `+$TOTAL` updates across `TotalReadoutScreen`, `MarqueeScreenPart`, `InnerAIScreenPart`, and `OuterScreenPart`.
  - **Buy & Sell Extraction + Tiered Flashlights + Pepper Spray + AI Operator:** Wired `ModeSwitchButton` (`BUY` ↔ `SELL`), `ConfirmPayButton` (`[E]`), `CheckoutPullLever` (`[F]`), and `AIPhoneUnit` (`[R]` shift-gated lore/hints) with full `DropShroudBody` hydraulic slam/extraction:
    - **BUY:** Purchases Weapons & Ammo Crates (`CombatService`), Tiered Flashlights (`Tier 0` basic spawn light → `Tier 1–3` upgraded optics in `FlashlightController`), Medkits, `[X]` Pepper Spray cone stun/repel, Adrenaline Stamina Kits, `[T]` Shoulder Clips, and Physical Van Upgrades (`UpgradeService` + `VanDamageService`).
    - **SELL:** Appraises and extracts monster ragdoll corpses (`BioSalvageService:GetCorpsesInRegion` / `SellCorpseFromChute`, dropped or carried on `PaymentPad`) and `[E]` deposited Specimen Pouch parts (`DepositPouchPrompt` -> `SellDepositedPartFromChute`).
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.NetDefs`, `ReplicatedStorage.Shared.ChuteShopDefs` (new)
  - `ServerScriptService.Server.Core.ServiceList`, `ServerScriptService.Server.Services.ChuteShopService` (new), `ServerScriptService.Server.Services.{UpgradeService,CombatService,BioSalvageService,FlashlightService}`
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChuteShopController` (new), `StarterPlayer.StarterPlayerScripts.Client.Controllers.{FlashlightController,CarryAnimController,ShiftController,HotbarController}`
  - `Workspace.StartArea.ChuteShop`, `ReplicatedStorage.Assets.ChuteShop` (`ItemTemplates` + lights)
- **New Dependencies:** `NetDefs` (`ChuteShopAction`, `ChuteShopFX`), Player attributes (`FlashlightTier`, `CarryingShopItem`, `CarriedShopItemId`, `CarriedShopItemName`, `CarriedShopItemPrice`, `PepperSprayCharges`), Van attribute (`UpgCCTV`).
- **Verification:** `loadstring` passed on all 14 modified/created scripts; Play Solo verified `42` shelf prompts, multi-item cart appraisal (`$695`), `BUY` checkout granting Weapons/FlashlightTier/VanUpgrades (`Crowbar` & `Shotgun`/`UVAnomalyLight`/`UpgEngine`), `SELL` mode lighting (`SellModeLamp = Neon`, `PadLED_G = 229`) & corpse extraction, `DropShroudBody` zero-drift return (`Y = 42.09`, `UpY = 1.0000`), and `0` game script errors in `get_console_output`.
- **Next Steps / Known Issues:** Build the **Bounty Board** and **Trophy Wall** in a follow-up pass.


## 2026-11-27 — Antigravity — ChuteShop Scale Down (`0.68×`) & Collider Fixes (`The game part`)
- **Summary of Changes:**
  - Scaled `BayBase`, `UpperTower`, `DropShroud`, and `MonitorsAndAI` to `0.68×` (`Size ≈ 23 × 59 × 20` studs, cleanly below the `87.28` warehouse roof with `10.4` studs of open walkway behind `ConveyorBelt`), scaled `ControlConsole` to `0.82×` at the front-right pad corner, and shifted `LeftShelves` (`-5.2` X) / `RightShelves` (`+5.2` X) inward to frame the chute symmetrically.
  - Enabled `BayFloorDeck.CanCollide = true`, rebuilt `BayColliders` (`PaymentPadFloor`, sloped `WedgePart` `FrontRampCollider`, `CurbColliderL/R`), added `UpperTower.TowerColliders` (4 corner columns + 3 upper throat walls), added 4 welded hollow `DropShroud` wall colliders (`ShroudWallF/B/L/R`), and enabled `CanCollide = true` on `RightShelves.VanHeavyPartsBay` floor props (`Upg_OffRoadTireStack`, `Upg_ArmorShutterKit`, `Upg_CargoRackBundle`).
  - Updated `ChuteShopService` (`getPadHalfExtents`) to compute pad scan bounds dynamically from `BayFloorDeck.Size` and synced `ReplicatedStorage.Assets.ChuteShop`.
- **Verification:** Edit raycasts confirmed `PadY = 3.09` (`PaymentPadFloor`), sloped `FrontRampCollider` (`2.64 -> 3.09`), and `CurbLY/RY = 4.61`; Play Solo verified standing on pad (`StandY = 6.09`, `DeckCol = true`), `DropShroudBody` cycle (`29.24 -> 21.90 -> 29.24`, `PosDiff = 0.000`), `Crowbar` purchase, and `0` game script errors.


## 2026-11-27 — Antigravity — ControlConsole Rebuild, AI Phone Removal & `[R]` BUY/SELL Mode Hood (`The game part`)
- **Summary of Changes:**
  - Removed `ControlConsole.AIPhoneUnit`, `AIPhonePrompt`, and all `"PHONE_04"` / voice-link text from `Workspace.StartArea.ChuteShop`, `ReplicatedStorage.Assets.ChuteShop`, and `ChuteShopService`.
  - Rebuilt `ControlConsole` & `BayCurbs_REPO` in Blender 5.3 (`e:\Documents\P.A.R.A.L.L.A.X\ChuteShop\build_console_fix.py`, Package `107574371623586`) as a watertight trapezoidal cabinet with zero wedge gaps, zero floating bars/lamps, a bolted gearbox-mounted `CheckoutPullLever` pivoting cleanly around its `AxleLocalOffset`, flush `TotalReadoutScreen` (`$0`), rear `ConduitBridge`, and flush `BayCurbs_REPO` top hazard caps.
  - Added a raised backlit **`ModeHeaderScreen`** (`> BUY GEAR < | SELL BODIES`, `[R] SWITCH BUY / SELL | [E] PAY / EXTRACT`) and moved `ModeSwitchPrompt` to **`[R]`** (plus `ClickDetector`s on `ModeSwitchButton`, `ConfirmPayButton`, and `CheckoutPullLever`) so it never conflicts with **`[E]`** `CheckoutPrompt`.
- **Verification:** `Edit` screenshots confirmed zero gaps/floating parts and crisp dual `ModeHeaderScreen` + `TotalReadoutScreen`; Play Solo verified `HasPhone = false`, `ModeKey = R`, `PayKey = E`, `SellBoxG = 229`, `SellNeon = true`, `ModeTilted = true`, `LevPulled = 0.48 -> LevReturn = 0.000`, `W1 = Crowbar`, and `0` game script errors.


## 2026-11-27 — Antigravity — `Monster13_Thumper` (The Screen-Breacher) 3D Studio Model (`The game part`)
- **Summary of Changes:**
  - Built **`Monster13_Thumper`** (*The Thumper / Screen-Breacher*, model-only, zero scripts) in Roblox Studio following the 15-bone `<BoneName>Pivot` articulated rig standard (`Root`, `Torso`, `Head`, `Jaw`, `UpperArmL/R`, `ForearmL/R`, `HandL/R`, `UpperLegL/R`, `LowerLegL/R`, `FootL/R`, `244` sculpted parts, `10.78` studs tall).
  - Features a hunched S-curved spine with dorsal spurs, exposed 6-pair ribcage, hollow matte-black eye sockets with recessed static pinpricks, unhinged jaw with jagged teeth, curled black hair, 10 brass-ringed bio-mechanical neck/cranial tubes + severed coaxial cables, stick-thin twin-bone limbs ending in needle claws, and shattered CRT bezel/glass shards on the left shoulder and right forearm.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.Monsters.Monster13_Thumper`, `Workspace.MonsterModels.Monster13_Thumper` (at `(272.50, 5.40, -77.80)`).
- **New Dependencies:** None (model only, unscripted).
- **Verification:** Verified via 3 `screen_capture` angles (`Thumper_Full_Front`, `Thumper_Face_Tubes`, `Thumper_Side_Back`) and live 3D preview (`244` parts).


## 2026-11-27 — Antigravity — `Monster14_TimberMaw` (The Rooted Goliath) 3D Colossal Studio Model (`The game part`)
- **Summary of Changes:**
  - Built **`Monster14_TimberMaw`** (*The Timber-Maw / The Rooted Goliath*, model-only, zero scripts) in Roblox Studio following the 18-bone `<BoneName>Pivot` colossal rig standard (`Root`, `TrunkCore`, `CanopyHead`, `FurnaceDoorL/R`, `RootBaseL/R`, and 6 two-segment spider-branch arms `Arm_L1..L3_U/L`, `Arm_R1..R3_U/L`, `223` sculpted parts, `31.47 × 32.39 × 23.34` studs).
  - Features 3 fused dead-pine trunks up to `Y = 32` with bare upper pine boughs & hanging moss, hinged split-bark chest maw doors framing a glowing 3-value molten amber sap-furnace core + dripping sap, gnarl-bark `CanopyHead` with blazing amber eyes & splintered fangs, uprooted basalt boulders in splayed root legs, and 6 spider-branch limbs ending in scythe-claws and tarsus spikes.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.Monsters.Monster14_TimberMaw`, `Workspace.MonsterModels.Monster14_TimberMaw` (at `(342.0, 0.0, -42.5)`).
- **New Dependencies:** None (model only, unscripted).
- **Verification:** Verified via 4 `screen_capture` angles (`TimberMaw_Full_Front`, `TimberMaw_Furnace_Fixed`, `TimberMaw_Wide_Arms`) and live 3D preview (`223` parts).


## 2026-11-29 — Antigravity — `Monster15_Mothman` (Omen of Disaster) High-Detail 3D Studio Model (`The game part`)
- **Summary of Changes:**
  - Built **`Monster15_Mothman`** (*Mothman — Omen of Disaster*, model-only, zero scripts) in Roblox Studio following the `<BoneName>Pivot` articulated rig standard (**34 bones** total: `Root`, `Torso`, `Head`, `AntennaL/R`, `UpperArmL/R`, `ForearmL/R`, `HandL/R`, `UpperLegL/R`, `LowerLegL/R`, `FootL/R`, plus **4 five-section wings** `WingUL_1..5`, `WingUR_1..5`, `WingLL_1..5`, `WingLR_1..5`, `286` sculpted parts, `11.52` studs tall).
  - Features big circular glowing crimson eyes with **7-layer Makima-style concentric rings**, dark hollowed eye sockets & sunken eyebag crescents, S-curved feathery plumose antennae (`11` pairs of barbs each), a multi-tiered dark-charcoal & smoke-grey fur scarf/ruff, starved sinewy limbs, **3 hooked front talons + 1 rear hallux talon** per foot (`Y = 0.00`), and 4 tattered cape-draped wings with glowing crimson concentric eyespots.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.Monsters.Monster15_Mothman`, `Workspace.MonsterModels.Monster15_Mothman` (at `(272.5, 0.0, -77.8)`).
- **New Dependencies:** None (model only, unscripted).
- **Verification:** Verified `37/37` textured Blender PBR `MeshPart`s (`max_tris = 1,196`), bounding box `6.65 × 10.99 × 3.66` studs (`MinY = 0.00`), streamed 65-part 3D preview, and `screen_capture` angles (`Mothman_Full_Front`, `Mothman_Face_Eyes_V2`, `Mothman_Back_Cape_V2`, `Mothman_Talons`).


## 2026-11-29 — Antigravity — Modular Grid Van Build System & 13 Custom Blender PBR Van Upgrades (`The game part`)
- **Summary of Changes:**
  - **13 Custom Blender 5.3 PBR Models (`e:\Documents\P.A.R.A.L.L.A.X\VanUpgrades\`):** Generated a `1024×1024` industrial-tactical PBR texture atlas (`VanUpgrades_Albedo/Roughness/Normal.png`), sculpted all 13 requested modules (`Camera`, `Screen_T1_Basic`, `Screen_T2_Courier`, `Screen_T3_TacticalDual`, `Screen_T4_CommandArray`, `Minigun`, `Blade`, `Spike`, `SpikedBumper`, `Ladder`, `Chair`, `GunRack_Compact`, `GunRack_Heavy`), uploaded all 3 collections to Group `382676491` (`99324416396361`, `94888824923799`, `92013103786495`), rigged `ReplicatedStorage.Assets.VanModules`, and stocked them in `ChuteShop` (`ChuteShopDefs`, `ChuteShopService`, `ReplicatedStorage.Assets.ChuteShop.ItemTemplates`, and `RightShelves`).
  - **Grid Build System (`VanBuildDefs`, `VanBuildService`, `VanBuildController`, `NetDefs`):** Replaced static `CabInterior.TrackerScreen`/`CamMonitor` + fixed `Cameras` with a free starter `Screen_T1_Basic` (`CabDash`) + 2 starter `Camera`s (`RearHeader`, `CargoBulkhead`), enforcing `W × H` cell occupancy across 12 rigid chassis-welded surfaces, `[R]` `90°` rotation, `[X]` module removal, and `MaxPower`/`MaxMounts` capacity limits.
  - **Co-op Gameplay, Weapons & Recoil Self-Damage:** Wired placed `Camera`s & `Screen_T1..T4` tiers into `VanCamController`, `ShiftController`, and `StareMonsterController` (Gremlin static, Stare gaze counterplay, Tier 2 split-screen, Tier 4 threat alerts + cargo lookout); added `CombatService` `GunRack` weapon stow/take, `VanClimb` `Ladder`s, `[E]` `Chair`s, manned `Minigun` turrets (`MinigunFire`), and `Blade`/`Spike`/`SpikedBumper` monster cleave/ramming **with `-5%.. -9%` van recoil self-damage** (`VanDamageService` + `VanBuildService`).
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.VanModules.*`, `ReplicatedStorage.Shared.VanBuildDefs`, `ReplicatedStorage.Shared.NetDefs`, `ReplicatedStorage.Shared.ChuteShopDefs`, `ServerScriptService.Server.Services.{VanBuildService, ChuteShopService, CombatService, VanDamageService}`, `ServerScriptService.Server.Core.ServiceList`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{VanBuildController, VanCamController, ShiftController, StareMonsterController}`, `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`, `Workspace.StartArea.ChuteShop.RightShelves`.
- **New Dependencies:** Remotes `VanBuildAction`, `VanBuildState`, `VanBuildFX`, `MinigunFire`; CollisionGroup `VanClimb`; Van attributes `VanPowerUsed`, `VanPowerMax`, `VanMountsUsed`, `VanMountsMax`, `PlacedCamIsStare`.
- **Verification:** `loadstring` compile check passed on all 13 scripts (`ALL_13_SCRIPTS_COMPILED_OK` + `POLISHED_SCRIPTS_COMPILED_OK`); Play Solo verified starter loadout, `Massless` welding, `BuyModule` + `Place` + `W × H` overlap rejection + `Remove` + re-place, `Blade` monster cleave + `-6%` `DmgBody` recoil self-damage, and `0` game script errors in `get_console_output`.


## 2026-11-29 — Antigravity — Authentic SA-80/CCTV Screens, Grid/Mouse-Lock Fix & R.E.P.O. PDA Physics Tether (`The game part`)
- **Summary of Changes:**
  - **Authentic 4-Tier `SA-80` & `CamMonitor` Screens (`ReplicatedStorage.Assets.VanModules.Screen_T1..T4`):** Rebuilt all 4 screen tiers directly from `CabInterior.TrackerScreen` + `CabDetail.Monitor` (`SA-80 // ROUTE TRACKER`, rotary knobs, sun-hood, `SCAN/ALRT/RNG` buttons, radar sweep) and `CabInterior.CamMonitor` + `CabDetail.CamMonitorRig` (`CH1–CH5` buttons, `LiveViewport`, `Tile1–Tile5`), wired in `ShiftController` and `VanCamController`.
  - **Zero-GUI Grid & Fullscreen Mouse Lock Fix (`VanBuildController`, `VanBuildDefs`):** Removed `VanBuildGui` and all `Modal = true` buttons so fullscreen first-person mouse stays locked; fixed horizontal `SurfaceGui` column inversion (`(s.Cols - c) * cellPx`) and `LockCenter` raycasting so green/red grid squares align 1:1 under the 3D ghost preview; nudged interior wall grid planes clear of `WallRib1..4`.
  - **R.E.P.O.-Style Click-and-Hold PDA Physics Tether (`TetherGrabService`, `TetherGrabController`, `WristService`, `CarryAnimController`, `ChuteShopService`, `PackageService`, `VanBuildService`):** Replaced `[E]` pickup prompts with Click-and-Hold `[LMB]` physics levitation (`AlignPosition` + `AlignOrientation`, scroll-wheel distance, `[R]` rotation), a curved glowing orange `Beam` from `ParallaxWristPDA.Screen.PDATetherEmitter`, dynamic `Right Arm` / PDA hand pointing (`LocalTransparencyModifier = 0` in 1st-person), physical `OwnedVanModules` spawning at `ChuteShop` checkout, and hold-to-detach on mounted van modules.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.VanModules.Screen_T1..T4`, `ReplicatedStorage.Shared.{VanBuildDefs, NetDefs}`, `ServerScriptService.Server.Services.{TetherGrabService, VanBuildService, WristService, ChuteShopService, PackageService}`, `ServerScriptService.Server.Core.ServiceList`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{TetherGrabController, VanBuildController, CarryAnimController, ShiftController, VanCamController}`, `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`.
- **New Dependencies:** Remotes `TetherAction`, `TetherAim`, `TetherFX`; `PDATetherEmitter` attachment on `ParallaxWristPDA.Screen`; `OwnedVanModules` workspace folder.
- **Verification:** `ALL_14_SCRIPTS_COMPILED_OK`; `screen_capture` confirmed authentic `SA-80` & `CamMonitor` visuals across all 4 tiers; Play Solo verified `hasVanBuildGui=false`, `modalUnlocked=false`, `hasSA80=true`, `hasCamMon=true`, `grabOk=true tetherActive=true hasBeam=true relOk=true`, and `0` game script errors in `get_console_output`.


## 2026-11-29 — Antigravity — Unobtainable Admin Emote `"Whatever"` with Anime Freeze-Frame Silhouette (`Graveyard Express`)
- **Summary of Changes:**
  - **Animations Hook & Preloading (`ReplicatedStorage.Assets.Animations.Animations`, `AssetPreloadController`):** Added `GeneralAnimations.GetEmote(emoteKey)` (normalizing numeric IDs to `rbxassetid://` and returning `nil` when `Emotes.Whatever == ""`) and extended `AssetPreloadController` to preload non-empty `anims.Emotes` entries automatically.
  - **Unobtainable Admin-Only Definition & Store/Ownership Gating (`LobbyEmoteDefs`, `DataService`, `HubLobbyService`, `HubLobbyController`, `SettingsController`):** Added `"Whatever"` (`Tag = "CINEMATIC"`, `Unobtainable = true`, `FreezeMarker = "FreezeFrame"`) with `LobbyEmoteDefs.IsFreeDefault` / `IsObtainableInStore` helpers so it is excluded from all Store/Daily/Weekly rotations, hidden from the `[B]` slot editor until owned, and blocked from `BuyOrEquipEmote` / `PerformEmote` unless explicitly granted in `DataService.EmotesOwned` (plus `DataService:GrantEmote` & `DataService:RevokeEmote`).
  - **Admin Cmdr Commands (`ServerScriptService.Cmdr.Commands.{giveemote,giveemoteServer,revokeemote,revokeemoteServer}`):** Added `giveemote` (`grantemote`, `addemote`) and `revokeemote` (`removeemote`, `takeemote`) under `Group = "Admin"` supporting `list` and case-insensitive ID/name lookup.
  - **Anime Black-and-White `"FreezeFrame"` Sequence (`EmoteChoreography`, `LobbyPlayerController`):** Plays `Animations.Emotes.Whatever` at `Action4` priority (`Looped = false`) and listens for `track:GetMarkerReachedSignal("FreezeFrame")` (with a procedural fallback dance when `Emotes.Whatever == ""` so it works immediately before pasting an ID). At `"FreezeFrame"`, freezes the `AnimationTrack` (`AdjustSpeed(0)`), locks character movement (`EmoteFreezeLock`), snapshots the exact posed character into a textureless solid-white `Neon` silhouette inside `PlayerGui.WhateverFreezeFrameGui` over a pure black backdrop (`Ambient`/`LightColor = (1,1,1)`), holds static, fades the white silhouette into black, and smoothly returns the screen to normal (with a fading white `Highlight` for remote spectators).
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Assets.Animations.Animations`, `ReplicatedStorage.Shared.{LobbyEmoteDefs,EmoteChoreography}`
  - `ServerScriptService.Server.Services.{DataService,HubLobbyService}`
  - `ServerScriptService.Cmdr.Commands.{giveemote,giveemoteServer,revokeemote,revokeemoteServer}` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{AssetPreloadController,LobbyPlayerController,HubLobbyController,SettingsController}`
- **New Dependencies:** `LobbyPlayerAction("EmoteFreezeLock")`, `Emotes.Whatever` entry in `Animations`, Cmdr commands `giveemote` / `revokeemote`, transient `PlayerGui.WhateverFreezeFrameGui` & `WhateverSilhouetteHL`.
- **Verification:** `loadstring` syntax checks passed `13/13` (`0` errors); Play Solo verified `62/62` preloaded assets (`0` failed), unobtainable rejection (`EmoteOwned_Whatever = false`, excluded from `GetPaidEmoteIds()`), `CmdrFunction:InvokeServer("giveemote whatever")` -> `EmoteOwned_Whatever = true`, `SetEmoteSlot` assignment, `WhateverFreezeFrameGui` spawning with `BackdropTrans = 0`, `9/9` visible solid-white `Neon` silhouette parts (`BadVisuals = 0`, `HrpTrans = 1`), clean fade & GUI cleanup (`guiGoneAfter = true`, `activeAfterEnd = ""`), `revokeemote whatever` cleanup, and `0` errors from our scripts in `get_console_output`.
- **Next Steps / Known Issues:** Paste your dance `rbxassetid://...` into `ReplicatedStorage.Assets.Animations.Animations.Emotes.Whatever` (with a `"FreezeFrame"` animation event marker at the pose-freeze timestamp) and commit open script drafts in Roblox Studio's **Drafts** widget.


## 2026-11-29 — Antigravity — Nearby-Viewer Through-Wall Freeze-Frame Silhouette for `"Whatever"` (`Graveyard Express`)
- **Summary of Changes:**
  - **Replicated Freeze-Frame Trigger (`HubLobbyService`, `LobbyPlayerController`):** Incremented `EmoteFreezeSeq` on the performing player when `EmoteFreezeLock(true)` fires and wired `LobbyPlayerController` to call `EmoteChoreography.TriggerRemoteFreezeFrame(plr)` on remote clients without loading duplicate competing `AnimationTrack`s.
  - **Nearby-Viewer Black-and-White Through-Object Screen Effect (`EmoteChoreography`):** Added `WHATEVER_VIEWER_RADIUS = 55`, extracted `runScreenFreezeFrame`, and added `PreviewNearbyViewerFreezeFrame`. Any viewer within `55` studs now gets the full-screen pure-black backdrop + `SilhouetteViewport` snapshot of ONLY the performer's solid-white `Neon` silhouette (matching the viewer's live camera when on-screen or looking toward the performer when off-screen), making the performer's silhouette cleanly visible even through walls/vans/objects without locking the viewer's movement; viewers beyond `55` studs fall back to the world `WhateverSilhouetteHL` highlight.
- **Studio Paths Modified:**
  - `ServerScriptService.Server.Services.HubLobbyService`
  - `ReplicatedStorage.Shared.EmoteChoreography`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.LobbyPlayerController`
- **New Dependencies:** Player attribute `EmoteFreezeSeq` (replicated counter), `PerformerUserId` attribute on `WhateverFreezeFrameGui`, `EmoteChoreography.WHATEVER_VIEWER_RADIUS`.
- **Verification:** `loadstring` syntax checks passed `3/3` (`0` errors); Play Solo verified `EmoteFreezeSeq` incrementing `0 -> 1` on performer freeze, nearby-viewer through-wall test at `20` studs behind an opaque wall (`nearOk = true`, `BackdropTrans = 0`, `HasWallInVp = false`, `NeonWhite = 9`, `BadVis = 0`, `nearGuiGone = true`), far-viewer exclusion at `90` studs (`farOk = false`, `farGuiFound = false`), and `0` errors from our scripts in `get_console_output`.
- **Next Steps / Known Issues:** Commit open script drafts in Roblox Studio's **Drafts** widget.


## 2026-11-29 — Antigravity — Cmdr `testwhatever` Other-Player POV Preview Command (`Graveyard Express`)
- **Summary of Changes:**
  - **Dummy Performer Viewer Preview (`EmoteChoreography`, `LobbyPlayerController`):** Added `EmoteChoreography.RunOtherPlayerPreview(distance, behindWall)` and `StopOtherPlayerPreview()` plus a `LobbyFX("PreviewWhateverOtherPlayer")` listener in `LobbyPlayerController` to spawn a cloned dummy performer ahead of the player (optionally behind a solid concrete wall) running the full `"Whatever"` dance + `"FreezeFrame"` viewer effect (`<= 55` studs through-object screen silhouette or `> 55` studs `WhateverSilhouetteHL`).
  - **Cmdr Admin Command (`ServerScriptService.Cmdr.Commands.{testwhatever,testwhateverServer}`):** Added `testwhatever [distance] [behindWall]` (aliases `previewwhatever`, `whateverpreview`, `whatevertest`, `Group = "Admin"`).
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.EmoteChoreography`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.LobbyPlayerController`
  - `ServerScriptService.Cmdr.Commands.{testwhatever,testwhateverServer}` (created)
- **New Dependencies:** `LobbyFX` event `"PreviewWhateverOtherPlayer"`, Cmdr command `testwhatever`, transient `Workspace.WhateverPreviewStage`.
- **Verification:** `loadstring` passed `4/4` (`0` errors); Play Solo verified `testwhatever 18 true` (`stageHasDummy = true`, `stageHasWall = true`, `BackdropTrans = 0`, `NeonWhite = 9`, `BadVis = 0`, `HasWallInVp = false`, `nearClean = true`), `testwhatever 70 false` (`farFoundHL = true`, `farHadGui = false`, `farClean = true`), and `0` errors from our scripts in `get_console_output`.
- **Next Steps / Known Issues:** Commit open script drafts in Roblox Studio's **Drafts** widget.


## 2026-11-29 — Antigravity — `"Whatever"` Post-Cutscene Pause, Rig Reset & Emote Wheel Preview Fixes (`Graveyard Express`)
- **Summary of Changes:**
  - **Extra `0.50s` Post-Cutscene Paused Pose (`EmoteChoreography`, `HubLobbyService`):** Kept `"Whatever"` (`rbxassetid://97914088634737`) frozen at `Speed = 0` (`TimePosition = 0.978`, preventing end-of-clip `DidLoop` wrap/cancel via `task.defer` and clamping `TimePosition < 0.05` back to `Length - 0.005`) through the entire black-and-white cutscene plus an extra `0.50s` after the screen fades back to normal so players outside the cutscene still see the frozen pose (increased `FreezeLockedUntil` to `+5.5s`, distant spectator highlight hold to `1.75s` + `0.50s` tail, and `RunOtherPlayerPreview` cleanup to `3.60s`). Fixed `clearActiveScreenFreeze` cancellation ordering and removed redundant same-frame `EmoteFreezeLock(false)` before `StopEmote` (which previously tripped `LobbyPlayerAction` `MinInterval`).
  - **Clean `Motor6D` Reset Between Emotes (`LobbyPlayerController`):** Fixed leftover `Motor6D.C0`/`Transform` twists when switching directly from procedural emotes (e.g., `Boat`) into `"Whatever"` by proactively snapshotting neutral defaults on `CharacterAdded`, unconditionally restoring defaults + resetting `Transform = CFrame.identity` on `onSeqChanged()`, exposing `ApplyCleanMotorDefaults`, and coalescing `ActiveEmote` + `ActiveEmoteSeq` signals via `task.defer` (`scheduleSeqChanged`) so `"Whatever"` plays once instead of twice.
  - **Real Animation in `[B]` Emote Wheel Preview (`HubLobbyController`, `AssetPreloadController`):** Updated `rebuildWheelPreviewRig` and `RenderStepped` to load and loop `Animations.Emotes.Whatever` (`rbxassetid://97914088634737`, `Looped = true`) directly inside the `WorldModel` without triggering the `"FreezeFrame"` cutscene, and restored `AssetPreloadController`'s missing `animMod` lookup.
- **Studio Paths Modified:**
  - `ReplicatedStorage.Shared.EmoteChoreography`
  - `ServerScriptService.Server.Services.HubLobbyService`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{LobbyPlayerController, HubLobbyController, AssetPreloadController}`
- **New Dependencies:** `LobbyPlayerController.ApplyCleanMotorDefaults`.
- **Verification:** `loadstring` passed `4/4` (`0` errors); Play Solo verified `69/69` preloaded assets (`7 animations, 62 images, 0 failed`), `Boat` (`boatDiff = 1.745`) -> `Whatever` (`whateverDiff = 0`, `playCount = 1`), `playingDuringGui = true` (`speedDuringGui = 0`, `timePosDuringGui = 0.978`), `TrackPlayingAfterGui = true` / `TrackSpeedAfterGui = 0` / `WalkSpeedAfterGui = 0` during the `0.50s` post-cutscene pause, clean release (`ActiveAfterHold = ""`, `TrackPlayingAfterHold = false`, `WalkSpeedAfterHold = 15.8`), `[B]` Emote Wheel looping `rbxassetid://97914088634737` with `CutsceneGuiPresent = false`, and `0` errors from our scripts in `get_console_output`.
- **Next Steps / Known Issues:** Commit open script drafts in Roblox Studio's **Drafts** widget.


## 2026-11-29 — Antigravity — Match `"Whatever"` Freeze to Cutscene Duration + Fix `NameOverhead` & Join/Leave Chat Scripts (`Graveyard Express`)
- **Summary of Changes:**
  - **Exact Cutscene Duration Sync (`EmoteChoreography`, `HubLobbyService`):** Removed the extra post-cutscene pause in `runScreenFreezeFrame` and distant spectator highlight branch so `"Whatever"` stops right as the black-and-white cinematic finishes returning the screen to normal (`RunOtherPlayerPreview` cleanup set to `3.05s`, `FreezeLockedUntil` set back to `+4.5s`).
  - **Fixed `ServerScriptService.NameOverhead`:** Rewrote cleanly (`--!strict`) while keeping all `script.Settings.*` values and `script.Rank` `BillboardGui` intact — fixed `WaitForChild("Iconds")` typo (`"Icons"`), removed non-existent `Name1` label write, fixed `GetRoleInGroup(0)` / string-comparison / unguarded `UserOwnsGamePassAsync` bugs, fixed the missing `end` on `if StatsShow == true` that trapped `CharacterAdded`, and moved async group/pass checks + `leaderstats` updates into non-blocking `task.spawn` handlers.
  - **Upgraded `PlayerJoinedScript` & `PlayerLeftScript` (`StarterPlayer.StarterPlayerScripts`):** Replaced deprecated `StarterGui:SetCore("ChatMakeSystemMessage", ...)` (which threw because `TextChatService` is active) with `TextChatService.TextChannels` `RBXSystem:DisplaySystemMessage` rich-text formatted notices (keeping `LegacyChatService` `pcall` fallback).
- **Studio Paths Modified:**
  - `ReplicatedStorage.Shared.EmoteChoreography`
  - `ServerScriptService.Server.Services.HubLobbyService`
  - `ServerScriptService.NameOverhead`
  - `StarterPlayer.StarterPlayerScripts.{PlayerJoinedScript, PlayerLeftScript}`
- **New Dependencies:** None.
- **Verification:** `loadstring` passed `5/5` (`0` errors); Play Solo `get_console_output` logged **0 errors and 0 warnings** (`69/69` assets preloaded), verified `Character.Head.Rank` attached (`"Mitch @MillionPlayzGamesAlt"`), and verified `"Whatever"` stops immediately when `WhateverFreezeFrameGui` completes (`ActiveEmote = ""`, `trackPlayingAfterGui = false`, `stopDelay = 0.162`).
- **Next Steps / Known Issues:** Commit open script drafts in Roblox Studio's **Drafts** widget.


## 2026-11-29 — Antigravity — Keep `"Whatever"` Cinematic Emoter-Only (Highlight Only for Others) & Add `0.10s` Marker Delay (`Graveyard Express`)
- **Summary of Changes:**
  - **Emoter-Only Cinematic & Highlight-Only Spectator View (`EmoteChoreography`, `testwhatever`, `testwhateverServer`):** Removed the nearby-viewer screen cinematic in `runFreezeFrameSequence` and `RunOtherPlayerPreview` so only the emoter gets the full-screen black-and-white snapshot, while all other players only see the solid-white `WhateverSilhouetteHL` highlight fade (`1.75s` hold -> `1.24s` fade). Updated `testwhatever` / `testwhateverServer` descriptions to match.
  - **`0.10s` Marker Delay (`EmoteChoreography`):** Added `WHATEVER_MARKER_DELAY = 0.10` (`onFreezeMarkerReached` / `onPreviewMarkerReached`) listening for both `"FreezeFrane"` and `"FreezeFrame"` with `FreezeScheduled` guards on `DidLoop` / `Stopped` so the animation plays `0.10s` past the marker before freezing.
- **Studio Paths Modified:**
  - `ReplicatedStorage.Shared.EmoteChoreography`
  - `ServerScriptService.Cmdr.Commands.{testwhatever, testwhateverServer}`
- **New Dependencies:** None.
- **Verification:** `loadstring` passed `3/3` (`0` errors); Play Solo verified `69/69` assets preloaded with `0` errors/warnings in `get_console_output`, `94852355551001` (`trackLen = 1.233`) firing `FreezeFrane` at `0.866s` with `delaySec = 0.125` (~`0.10s`) and clean teardown (`emoterClean = true`), and `testwhatever 18 false` showing `WhateverSilhouetteHL` (`hlFound = true`) with `screenGuiAppearedForViewer = false` and `previewClean = true`.
- **Next Steps / Known Issues:** Commit open script drafts in Roblox Studio's **Drafts** widget.


## 2026-11-29 — justhyne1205 (via Antigravity) — Pip & Parcel Mascots, Interactive CRT Boot Screen, & Factory/Chaser Bugfixes
- **Summary of Changes:**
  - **Pip & Parcel Mascots (`FactoryMascotController`, `LobbyMascotController`, `Assets/Mascots/*`):** Built and imported custom Blender 5.3 mascot rigs for **Pip** (`Workspace.Factory.PipMascot` + `Workspace.Factory.PipBoxBunker` in `"The game part"`) and **Parcel** (`Workspace.ParcelMascot` in `"Graveyard Express"` Lobby). Added pure GUI-vector pastel CRT expressions for Pip (`idle`, `blink`, `joy`, `starry`, `worried`, `shocked`, `panic`) and custom expressions + reactive purchase chatboxes for Parcel, anti-spam petting cooldown (`3.5s`) on both mascots, character-matched talking voice chirp SFX, tightened Pip's antenna micro-sway, and fixed Pip's Purge Protocol warning bounce & inward arm clipping.
  - **Interactive CRT Terminal Loading Screen (`ReplicatedFirst.ParallaxBootScreen`):** Installed an interactive retro-CRT terminal boot/loading screen matching the game's terminal aesthetic across both `"Graveyard Express"` Lobby (`v209`) and `"The game part"` (`v639`).
  - **Factory Arrival, Quota Incineration & Colossal Chaser Fixes (`ShiftService`, `MonsterService`, `ChaseMonsterController`, `v641`):** Fixed premature Colossal Skinwalker door-banging before the van entered the facility, fixed quota-miss incineration triggering cleanly, and fixed Colossal Skinwalker arms phasing through the garage shutter.
- **Studio Paths Modified/Created:**
  - `ReplicatedFirst.ParallaxBootScreen` (Lobby & Main Game)
  - `Workspace.Factory.{PipMascot, PipBoxBunker}`, `Workspace.ParcelMascot` (Lobby)
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{FactoryMascotController, LobbyMascotController, ChaseMonsterController}`
  - `ServerScriptService.Server.Services.{ShiftService, MonsterService}`
- **Repository Files Modified/Created:** `Assets/Mascots/*`, `DEVLOG.md`, `GAME_DESIGN.md`.


## 2026-11-29 — justhyne1205 (via Antigravity) — Pip 3-Strike Defense, Pink Pip Death Dossier, Upgraded Box Animation, Eerie Alarm & Glitched P.A.R.A.L.L.A.X. AI Voice
- **Summary of Changes (`"The game part"`, `v649` -> `v656`):**
  - **Invincible Shared 3-Strike Anti-Shooting System (`CombatService`, `TaxConfig`, `ShiftService`):** Made Pip 100% invincible against all firearms (multi-pellet shotguns count as 1 strike per shot; strikes reset in `ShiftService.ResetEverythingToZero`).
    - *Strike 1:* Harmless pastel-pink spark ricochet + ping SFX + CRT glitch/recoil + shocked dialogue.
    - *Strike 2:* Pip dives into `PipBoxBunker` (`15.5s` hide), applies `+2.5%` Corporate Mascot Vandalism Fine (`TaxConfig.DamageTaxPerKind.Mascot = 0.025`), and broadcasts a P.A.R.A.L.L.A.X. PA warning.
    - *Strike 3+ (Shared Across Crew, Shooter-Only Lethality):* Any player who shoots Pip (or her sealed bunker) triggers a glowing pastel-pink ricochet beam back (`CombatController`) that instantly kills **only the shooter** (`LastThreatSource = "PipRicochet"`, `DeathService:RecordThreatDamage`) while innocent teammates stay alive.
  - **Custom Pink Pip Death Dossier Card (`DeathService`, `DeathScreenController`):** On `CauseId == "PipRicochet"`, transforms `[TAB 03] // THREAT_DOSSIER.DAT` into pastel-pink **`[TAB 03] // PIP_DOSSIER.EXE ^ ^`** with a mini pastel-blue Pip CRT TV + pink bow (`PipFaceWidget`) randomly showing `PipJoy`, `PipStarry`, or `PipHappy` alongside 6 randomized teasing quotes spoken by Pip (cached per death so `UpdateOnly` refreshes don't flicker, and cleanly restored to standard red on non-Pip deaths).
  - **Fixed Box Hinges & Upgraded Box Open / Pip Hop-In Choreography (`Workspace.Factory.PipBoxBunker`, `FactoryMascotController`):** Fixed swapped `Bunker_FlapL`/`Bunker_FlapR` outer crease pivots (plus dynamic `captureFlapHingeRig` and hiding `Box_17_Details.TapeSeam` while open/sealed), and rebuilt both hide (`~2.55s`) and emerge (`~2.42s`) animations with staggered `easeOutBack` flap opening, Pip anticipation crouch + smooth parabolic hop-in, weighted steel hatch descent/clamp + recoil shudder, and foley SFX.
  - **Scary Eerie Box Alarm & Glitched P.A.R.A.L.L.A.X. AI Voice (`FactoryMascotController`, `AudioController`, `ShiftController`):** Added a 3-layer eerie box bunker alarm (`PipBoxAlarmMain`, `PipBoxAlarmPulse`, `PipBoxAlarmDrone`) synced with the crimson pulsing hatch beacon while `AudioController` smoothly ducks/warps `FactoryTheme` (`0.34 -> ~0.046`). Wired `ShiftController` `DispatchPA` (`VoiceMode == "ParallaxGlitch"`) to Roblox's native `AudioTextToSpeech` (`VoiceId = "2"`, `Pitch = 0.2`, `Speed = 0.94`, `Volume = 1.05`, `masterFader = 0.72`) through an overhead PA bandpass + subtle metallic vocoder shimmer + distortion (`0.26` base / `0.58–0.74` glitch bursts) + warehouse echo + real-time syllable-stutter & crimson banner text-glitch loop.
- **Studio Paths Modified:**
  - `Workspace.Factory.PipBoxBunker.{Bunker_FlapL, Bunker_FlapR}`
  - `ReplicatedStorage.Shared.TaxConfig`
  - `ServerScriptService.Server.Services.{CombatService, ShiftService, DeathService}`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{CombatController, DeathScreenController, FactoryMascotController, AudioController, ShiftController}`
- **New Dependencies:** Workspace attributes `PipShootStrikes`, `PipLastStrike`, `PipLastHitPos`, `PipLastShooterUserId`, `PipShootSeq`, `PipHideUntil`; `TaxConfig.DamageTaxPerKind.Mascot`; `DeathService` cause `"PipRicochet"`; `CombatFX` kind `"PipRicochet"`; `DispatchPA` fields `VoiceMode = "ParallaxGlitch"` & `SpeechText`.
- **Verification:** `loadstring` passed across all modified scripts; Play Solo verified Strikes 1 -> 2 -> 3 (`RunDamageTaxAdd = 0.025`, `LastThreatSource = "PipRicochet"`), visual `screen_capture` confirmed Pink Pip Death Dossier (`PipJoy` & `PipStarry`) + clean normal-death red reset, verified outer-hinge flap opening (`FlapL=(+4.35, 3.35)`, `FlapR=(-4.39, 3.31)`, `TapeTrans=1`), verified alarm louder than ducked `FactoryTheme` (`0.046`), and verified `AudioTextToSpeech` loaded & played cleanly (`IsLoaded=true, IsPlaying=true`) with `0` script errors.


## 2026-11-29 — justhyne1205 (via Antigravity) — SpireStalker 4-Legged Arachnid Horror Monster (Blender 5.3 Model & Studio Import Scaling)
- **Summary of Changes:**
  - **Blender 5.3 Sculpted & Rigged Horror Model (`Assets/SpireStalker/*`):** Built the towering 4-legged arachnid spire-head stalker (`4,462` verts / `8,610` tris, 2 material slots, zero Emissive map conflicts) with dry matte charred fibrous skin (`1024×1024` Color + Roughness), a unified seamless crooked/fluted conical spire head with 3D recessed hollow eye sockets and a painted `1024×1024` bone-pale cracked mask face, erratic curved dark cheek hair wisps, suspended teardrop torso with low-profile dorsal vertebrae, seamless wrists flowing into 5-talon splayed skeletal spider-hands, and a **19-bone Skinned Spider Armature** (`Root`, `Torso`, `Neck_01/02`, `Head`, `Spire_01/02`, `Leg_FL/FR/BL/BR_Upper -> Lower -> Hand/Foot`, `0` unweighted verts).
  - **Roblox Studio Import Scaling (`"The game part"`, `v664`):** Scaled the imported skinned model (`Workspace.Scene`) cleanly by **`3.2×`** via `Model:ScaleTo()` (`6.7 × 7.4 × 7.6` -> **`21.4 × 23.6 × 24.4` studs**) while keeping its claws planted flush at `MinY = 1.91`.
- **Studio Paths Modified:** `Workspace.Scene` (`The game part`, `v664`).
- **Repository Files Created:** `Assets/SpireStalker/{SpireStalker.blend, SpireStalker_Roblox.fbx, SpireStalker_Roblox.glb, SpireStalker_Preview_*.png}`, `DEVLOG.md`, `GAME_DESIGN.md`, `LESSONS.md`, `.gitignore`.
- **Next Steps / Known Issues:** Commit any open script drafts in Roblox Studio's **Drafts** widget; next step for `SpireStalker` is renaming/organizing into `MonsterModels`, adding spider-gait animations, and wiring its gameplay AI when ready.


## 2026-11-30 – Riplatki (via Claude) – Personal Character Upgrades (Health/Speed Training at Terminal) (`The game part`)
- **Summary of Changes:**
  - Implemented **Personal Upgrades** system at the existing `Workspace.StartArea.PersonalUpgradeStation` terminal.
  - **Server (`ShopService`):** Added `UPGRADE_CONFIGS` for **Health** (+20 max health per level, 3 tiers, $125/$225/$325) and **Speed** (+2 walk speed per level, 3 tiers, $150/$275/$400). Created `PurchasePersonalUpgrade` RemoteFunction with distance validation (≤20 studs to `TerminalScreen`), team cash spend via `ShiftService:TrySpendCash`, fallback to personal cash via `DataService:TrySpendPersonalCash`, attribute-based level storage (`PersonalUpgradeHealth`, `PersonalUpgradeSpeed`), and automatic reapplication on `CharacterAdded` (persists through respawn).
  - **Client (`PersonalUpgradeController`):** Built pixel-style modal GUI (`StarterGui.PixelGame_PersonalUpgrades` → cloned into `PlayerGui`) with health/speed upgrade rows, tier pips (green/empty), dynamic pricing, cash display (team + personal), status messages, and CRT phosphor sweep animation. Wired `OpenShop` RemoteEvent to show GUI for `shopId="PersonalUpgrades"`; buttons invoke `PurchasePersonalUpgrade` RemoteFunction.
  - **ShiftService:** Added `TrySpendCash(amount)` for atomic team cash deduction and leaderstats sync.
  - **ControllerList:** Registered `PersonalUpgradeController` in Phase 4 (after `ShiftController`).
  - **Architecture:** Follows Service/Controller pattern via `ReplicatedStorage.Shared.Loader`; uses existing `ShopPrompt` tag + `ShopId` attribute on terminal's `ProximityPrompt`.
- **Studio Paths Modified/Created:** `ServerScriptService.Server.Services.ShopService` (UPGRADE_CONFIGS, purchase handler, RemoteFunction setup, character upgrade application), `ServerScriptService.Server.Services.ShiftService` (TrySpendCash), `StarterPlayer.StarterPlayerScripts.Client.Controllers.PersonalUpgradeController` (new), `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList` (added PersonalUpgradeController), `StarterGui.PixelGame_PersonalUpgrades` (template GUI).
- **New Dependencies:** RemoteFunction `ReplicatedStorage.Remotes.PurchasePersonalUpgrade` (created by `ShopService:Init()`), RemoteEvent `ReplicatedStorage.Remotes.OpenShop` (existing), player attributes `PersonalUpgradeHealth`, `PersonalUpgradeSpeed`, character attributes `PersonalUpgradeBaseMaxHealth`, `PersonalUpgradeBaseWalkSpeed`.
- **Next Steps / Known Issues:** Playtest to verify end-to-end flow (approach terminal → prompt → GUI → purchase → cash deduct → stats apply → persist on respawn). Ensure `Remotes` folder exists at server start for `PurchasePersonalUpgrade` creation.
- **Verification:** Code compiles with `--!strict`; all referenced remotes/templates exist; terminal has `ProximityPrompt` with `ShopId="PersonalUpgrades"`; GUI template matches controller expectations.


## 2026-12-01 — Antigravity — Custom Studio SA-40/SA-80+/SA-120/SA-900 Van Screens & ChuteShop Props (`The game part`)
- **Summary of Changes:**
  - **Rebuilt 4 Progressive Van Screens in Studio (`ReplicatedStorage.Assets.VanModules.Screen_T1_Basic..Screen_T4_CommandArray`):** Replaced all Blender `MeshPart`s (`0` `MeshPart`s remaining) with authentic evolutions of `CabInterior.TrackerScreen` (`SA-80 // ROUTE TRACKER`) and `CabInterior.CamMonitor`:
    - `Screen_T1_Basic` (`SA-40 // BUDGET SURPLUS`): Battered olive-grey surplus CRT with electrical tape X-patch, glass crack, 1 dial + missing-knob bare shaft, bent coat-hanger antenna, dangling wire, single `CAM` toggle button, and toggleable Radar/CCTV.
    - `Screen_T2_Courier` (`SA-80+ // ROUTE TRACKER`): Full `CabDetail.Monitor` + top-right bolt-on auxiliary `CamMonitor` pod (`CamBtn1..3`).
    - `Screen_T3_TacticalDual` (`SA-120 DUAL`): Unified gunmetal armored console with full-width sun visor, chrome grab bar, center divider w/ guarded toggles + 5-LED signal bar, dual antennas, left `TrackerScreen` + 3 dials, and right `CamMonitor` + `CamBtn1..5`.
    - `Screen_T4_CommandArray` (`SA-900 // PARALLAX`): Wrap-around 3-screen workstation with overhead visor + warm amber map-light, lower desk lip w/ keypad & encoders, center `CamMonitor` + `CamBtn1..5`, angled left `TrackerScreen` + 3 dials, angled right `CamMonitorLookout` + `STARE-LOCK` LED bar, and dual high-gain antennas.
  - **`ChuteShop` Props & Catalog (`ChuteShopDefs`, `ChuteShop.ItemTemplates`, `RightShelves.VanHeavyPartsBay`):** Replaced `Mod_Screen_T1..T4` (`0.42×` scale) and `ShelfProp_Mod_Screen_T1..T4` with the new Studio models (`0` `MeshPart`s), and added `Mod_Screen_T1` (`$60`) to `ChuteShopDefs`.
  - **Tier UI Wiring (`ShiftController`, `VanCamController`):** Added pulsing crimson `ThreatAlertBanner` on `tier >= 4`; hooked `CamBtn1..5` `ClickDetector`s on `tier >= 2` and single-click Radar/CCTV toggle on `tier == 1`.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.VanModules.Screen_T1_Basic..Screen_T4_CommandArray`, `ReplicatedStorage.Assets.ChuteShop.ItemTemplates.Mod_Screen_T1..T4`, `Workspace.StartArea.ChuteShop.RightShelves.VanHeavyPartsBay.ShelfProp_Mod_Screen_T1..T4`, `ReplicatedStorage.Shared.ChuteShopDefs`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{ShiftController, VanCamController}`.
- **Verification:** `loadstring` compile check passed (`COMPILED_OK` across `ChuteShopDefs`, `ShiftController`, `VanCamController`); `screen_capture` + Yggdrasil Live Preview (`231` parts) confirmed all 4 screens; Play Solo verified `Screen_T1_Basic_31e3dd` (`mesh=0`, `nonMassless=0`, `anchored=0`, `tracker=true`, `cam=true`), `ShelfProp_Mod_Screen_T1..T4` (`mesh=0`), and `0` game script errors in `get_console_output`.


## 2026-12-01 — Antigravity — Separated Tracker & Camera Screens, DeliveryVan-Style Modules & Wheels, ChuteShop Tether Fix & [E] Box Removal (`The game part`)
- **Summary of Changes:**
  - **Separated Route Trackers & Dedicated Camera Monitors (`VanModules`, `VanBuildDefs`, `ChuteShopDefs`, `VanBuildService`, `VanCamController`):**
    - Removed stapled multi-screen combos: `Screen_T1_Basic` (`SA-40`, `2×2`), `Screen_T2_Courier` (`SA-80`, `2×2`), `Screen_T3_TacticalDual` (`SA-120`, `3×2`), and `Screen_T4_CommandArray` (`SA-200`, `3×2`) are now single-unit progressive Route Trackers (`ShiftController`).
    - Added separate dedicated camera monitors `CamMonitor_T1` (`CV-10`, `2×2`, free starter on `CabHeader`) and `CamMonitor_T2` (`CV-50`, `3×2`, `CamBtn1..5` + `CamBtnAll`), driven by `VanCamController` via `CamMonitorTier`.
  - **100% `DeliveryVan`-Style Studio Models (`0` Blender `MeshPart`s in `VanModules` & Van Shop Bays):**
    - Rebuilt `Upg_OffRoadTireStack` directly from the 43-part `DeliveryVan.Wheels.WheelFL` assembly (`0.42×` scaled 2-tire stack with ratchet strap).
    - Rebuilt all 9 remaining Blender `VanModules` (`Camera`, `Chair`, `Ladder`, `GunRack_Compact`, `GunRack_Heavy`, `Blade`, `Spike`, `SpikedBumper`, `Minigun`) and the 6 `Upg_*` van shop props in `DeliveryVan`'s dark-steel, diamond-plate, safety-yellow, and red/white reflector Studio style.
  - **R.E.P.O. Tether Grab Fix on `ChuteShop` & `[E]` Package Grab Removal (`ChuteShopService`, `TetherGrabController`, `TetherGrabService`, `PackageService`, `ShiftController`):**
    - Disabled `CanQuery` on all 4 `ShelfFrame`s / `ShelfTierGlow` / `CategoryHeader`s and enabled `CanQuery = true` on all shelf props + loose shop items; added client raycast exclusion for shelf frames and pulled `SpawnLooseShopItemForTether` spawns `1.35` studs clear of shelves.
    - Destroyed `PickupBoxPrompt` in `PackageService` (`hookDeliveryBox`, `refreshPromptState`) and stopped `ShiftController:updateBoxPromptVisibility` from re-enabling `[E]` on `DeliveryBox`es.
- **Verification:** `ALL_9_SCRIPTS_COMPILED_OK`; Play Solo QA verified separated `Screen_T1_Basic` + `CamMonitor_T1` + `2` `Camera`s on starter van (`0` `MeshPart`s, `Massless=true`), `0` `MeshPart`s across all `15` `VanModules` and `VanHeavyPartsBay`/`VanUpgradesRackBay`, `TetherAction("Grab")` working on `Glock` and `Upg_OffRoadTireStack` with orange `PDATetherBeam`, `0` enabled `PickupBoxPrompt`s on `DeliveryBox`es, and `0` game script errors in `get_console_output`.


## 2026-11-30 — Antigravity — 6 New Tiered Van Upgrades (Fuel, Power, Medbay, Glass, Horn, Shock) (`The game part`)
- **Summary of Changes:**
  - **Shared Catalog & Helpers (`VanUpgrades`, `ChuteShopDefs`):** Added 6 new 3-tier van stat upgrades to `VanUpgrades.Order` & `Defs` (alongside `IconAsset` metadata and gameplay multiplier helpers):
    1. **`FuelTank` (Auxiliary Fuel Tank):** `-20% / -38% / -55%` fuel burn (`VanDrive`) and tops `VanFuel` to `100` on install.
    2. **`Generator` (Auxiliary Power Bank):** `+4` Max Power, `+1` Max Mount (`VanBuildService`), and `+20%` `[Q]` boost recharge (`VanController`) per tier.
    3. **`MedStation` (Cab Trauma Medbay):** Passively heals injured players inside `DeliveryVan` (`+2 / +4 / +6.5 HP/s`) and boosts stamina regen (`UpgradeService`).
    4. **`ReinforcedGlass` (Ballistic Laminated Glass):** `-25% / -50% / -75%` windshield & side glass damage (`VanDamageService` + `GremlinMonster`), `+2.5s / +5.0s / +8.0s` Window Monster hold & `+15%/lv` fight punch bonus (`WindowMonster`), and slower Gremlin hood crawl (`GremlinMonster`).
    5. **`SonicHorn` (Sonic Airhorn Array):** Boosts `[H]` horn volume/range (`VanDrive`), multiplies horn flinch/scatter (`+35% / +70% / +100%`) across `ChaseMonster` (up to `3` stun charges), `CargoMonster`, and `FogMonster`, and staggers/pushes back `WindowMonster` and `DoorMonster`.
    6. **`ShockCoil` (Arc Shock Hull Coils):** Electrified roof coils automatically discharge (`45s / 28s / 16s` cooldown) to repel latched `WindowMonster`, `DoorMonster`, `CargoMonster`, or `GremlinMonster` threats with welding spark FX (`UpgradeService`).
  - **Studio UI, 3D Van Attachments & ChuteShop Crates:** Added 6 pixel-styled rows (`Row_FuelTank..Row_ShockCoil`) to `StarterGui.PixelGame_VanUpgrades`, 6 massless welded attachment folders (`Group_FuelTank..Group_ShockCoil`) to `Workspace.DeliveryVan.UpgradeAttachments`, and 6 `DeliveryVan`-style Studio models (`0` `MeshPart`s) to `ReplicatedStorage.Assets.ChuteShop.ItemTemplates` + `Workspace.StartArea.ChuteShop.RightShelves.VanUpgradesRackBay`.
  - **Services & Client Sync (`UpgradeService`, `VanBuildService`, `ShiftService`, `DeathService`, `WristService`, `UpgradeShopController`, `WristMenuController`):** Wired install hooks, budget refreshes, full shift resets, Wrist PDA `AUX SYSTEMS` status readout, and dynamic 3D attachment visibility.
- **Studio Paths Modified/Created:**
  - `ReplicatedStorage.Shared.{VanUpgrades, ChuteShopDefs}`
  - `ReplicatedStorage.Assets.ChuteShop.ItemTemplates.Upg_{AuxFuelTank, PowerGenerator, CabMedStation, BallisticGlassKit, SonicAirhornKit, ArcShockCoil}`
  - `Workspace.StartArea.ChuteShop.RightShelves.VanUpgradesRackBay`
  - `Workspace.DeliveryVan.UpgradeAttachments.Group_{FuelTank, Generator, MedStation, ReinforcedGlass, SonicHorn, ShockCoil}`
  - `Workspace.DeliveryVan.VanDrive`
  - `StarterGui.PixelGame_VanUpgrades.Backdrop.Panel.UpgradesContainer`
  - `ServerScriptService.Server.Services.{UpgradeService, VanBuildService, ShiftService, DeathService, WristService, VanDamageService}`
  - `ServerStorage.Modules.Monsters.{WindowMonster, GremlinMonster, ChaseMonster, CargoMonster, FogMonster, DoorMonster}`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{VanController, UpgradeShopController, WristMenuController}`
- **New Dependencies:** Van attributes `UpgFuelTank`, `UpgGenerator`, `UpgMedStation`, `UpgReinforcedGlass`, `UpgSonicHorn`, `UpgShockCoil`, `VanShockReadyAt`; `VanBuildService:RefreshBudgets()`.
- **Verification:** Edit-mode audit compiled `18/18` modified scripts (`0` failures) with `UIIssues=NONE` and `ShopIssues=NONE`; Play Solo verified all `10/10` UI rows visible, `UpgradeAction("Buy")` + `ChuteShopAction` checkout installing upgrades (`FuelTank=2`, `Generator=1`, `MedStation=1`, `ReinforcedGlass=1`, `SonicHorn=1`, `ShockCoil=1`), `VanPowerMax` `10->14` & `VanMountsMax` `8->9`, all 6 `Group_*` 3D parts toggling visible, `VanFuel` topping to `100`, `ReinforcedGlass` extending `WindowThreatDuration` to `11.5s`, `ShockCoil` auto-zapping `WindowMonster` (`WinAfterZap=''`, `VanShockReadyAt>0`), `MedStation` healing inside van (`50.0 -> 58.6` HP in `2.4s`), and `0` errors from our scripts in `get_console_output`.
- **Next Steps / Known Issues:** Commit any open script drafts in Roblox Studio's **Drafts** widget.

## 2026-11-30 — justhyne1205 (via Antigravity) — SpireStalker AI, Procedural 4-Leg Spider IK, TreeLeap Spook (Shift 3) & Lethal Forest Drag (Shift 4+)
- **Summary of Changes (`"The game part"`, `v686`):**
  - **Glowing Pale Face & Matte Charred Rig Prep (`Workspace.MonsterModels.SpireStalker`, `ReplicatedStorage.Assets.Monsters.SpireStalker`):** Moved/renamed `Workspace.Scene` (`3.2×`, `21.4 × 23.6 × 24.4` studs) cleanly into `MonsterModels` & `ReplicatedStorage.Assets.Monsters`, cleared chrome `RoughnessMap` glare on `SpireStalker_BodyMesh` (`Enum.Material.Fabric`), brightened `SpireStalker_BodyMesh2` face albedo, and attached a tight cool-white `SpireFaceLight` (`PointLight`, `Brightness = 4.2`, `Range = 5.4`) onto `Head.FaceGlowAttachment` so its pale mask glows ghostlily from the dark treeline while hollow eye sockets stay pitch black.
  - **Server AI & Shift 3 / Shift 4+ Escalation (`SpireStalkerMonster`, `MonsterService`, `NetDefs`, `CombatService`):**
    - *Shifts 1–2:* Never spawns naturally.
    - *Shift 3 (`Spook` mode):* Stealthily prowls and watches the van from the dark treeline (`58–102` studs off-road). Approaching (`<= 50` studs on foot / `<= 38` van), shining lights, or shooting triggers a terrifying **`TreeLeap`** (crouch → explosive `+32`-stud vault into the treetops → canopy fade/despawn, never attacking on Shift 3).
    - *Shift 4+ (`Hunt` mode):* Getting too close (`<= 44` studs), beaming flashlights/headlights (`SpireLightProvoke`), or shooting it **ENRAGES** it into a frantic high-speed spider gallop targeting the nearest player. **100% unkillable** (`MonsterService:ApplyCombatHit` returns `Outcome = "Immune"` — bullets never kill it or free grabbed teammates, only enrage it). Catching a player drags them deep into the dark woods (`23.5` studs/s, `AntiExploitService:ExemptMovement`, weapons blocked) dealing heavy continuous damage (`13 HP / 0.85s`) until the **victim alone spams `[E]` 15 times** (`SpireStruggleMash`) to wrench free and force a `TreeLeap` retreat.
  - **Disturbing Procedural 4-Leg Spider IK & Horror UX (`SpireStalkerController`, `ControllerList`, `AudioController`):** Analytical 2-bone world-space ground-pinned spider IK (`solveSpiderKnee` + `aimBoneY` on `Bone.Transform`) with alternating diagonal leg lifts (`+5.2` to `+9.4` studs high), airborne tremor, low suspended torso sway, uncanny sideways head-cock tracking (`±26°`), random bone-crack horror micro-twitches, canopy leaf-burst VFX on `TreeLeap`, Flashlight `[F]` & Headlight `[L]` beam detection, spatial arachnid SFX, pulsing crimson `SpireStruggleGui` + custom `[E]` ring (`WRENCH FREE (n/15)`), and `AudioController` silence-duck / terror swell.
  - **Pip's Shift 4 Warning, Death Dossier, Bestiary & Admin Cmdr (`FactoryMascotController`, `DeathService`, `BestiaryDefs`, `Cmdr.Commands.spirestalker`):** Pip automatically panics and delivers a 3-line warning across the Factory (`135`-stud radius) starting on Shift 4 (plus Shift 3 subtle tree foreshadowing), warning players not to shoot it or shine lights at its pale face and to spam `[E]` 15 times if dragged. Added `DeathService.ENTITY_DOSSIERS.SpireStalker`, `BestiaryDefs.SpireStalker`, and Cmdr `spirestalker [spook|hunt|enrage|leap|clear]`.
- **Studio Paths Modified/Created:**
  - `Workspace.MonsterModels.SpireStalker`, `ReplicatedStorage.Assets.Monsters.SpireStalker`
  - `ReplicatedStorage.Shared.{NetDefs, BestiaryDefs}`
  - `ServerStorage.Modules.Monsters.SpireStalkerMonster` (created)
  - `ServerScriptService.Server.Services.{MonsterService, DeathService, CombatService}`
  - `ServerScriptService.Cmdr.Commands.{spirestalker, spirestalkerServer}` (created)
  - `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`
  - `StarterPlayer.StarterPlayerScripts.Client.Controllers.{SpireStalkerController (created), FactoryMascotController, AudioController}`
- **New Dependencies:** Remotes `SpireLightProvoke`, `SpireStruggleMash`; CollectionService tag `ActiveSpireStalker`; Workspace attributes `SpireStalkerActive`, `SpireStalkerState`; Player attributes `SpireGrabbed`, `SpireStruggleHits`, `SpireStruggleGoal`; Cmdr command `spirestalker`.
- **Verification:** `loadstring` passed `12/12`; Play Solo verified Pip's automatic Shift 4 warning across the Factory, Shift 3 `Spook` mode (`LegIK=true`, `HeadTrack=true` → approach → `TreeLeap` `Y=16.5+` → clean canopy despawn, `Grabbed=nil`), Shift 4+ `Hunt` mode unkillable gunshot enrage (`State=Enraged`, `Reason=Gunshot`, `StillAlive=true`), light provocation (`State=Enraged`, `Reason=Light`), deep-forest drag (`DragDist=35.8`, `HP=98->56`, `Threat=SpireStalker`, `StruggleGuiCreated=true`), 15× `[E]` clean escape (`Grabbed=false`, `State=TreeLeap`, `Reason=Escaped`), and **0 console errors**.
- **Next Steps / Known Issues:** Commit any open script drafts in Roblox Studio's **Drafts** widget.

## 2026-11-30 — justhyne1205 (via Antigravity) — SpireStalker Added to Wrist Menu Admin Panel (Spawner + Full 4-Leg IK Monster Piloting)
- **Summary of Changes (`"The game part"`, `v687`):**
  - **Wrist Admin Panel Spawner (`WristMenuController.MONSTER_CATALOG`):** Added **`SpireStalker`** right below `Colossal Chaser` in `// 1. MONSTERS & FINISHERS` with 5 quick actions: `Spawn Shift 3 Spook (TreeLeap)`, `Spawn Shift 4+ Hunter (Lethal)`, `Enrage SpireStalker Now`, `Trigger Canopy TreeLeap`, and `Clear SpireStalker`.
  - **Server Pilot Rig & Abilities (`WristService`):** Mapped `SpireStalker` in `DEV_MONSTER_ASSET_MAP` (`height = 22.0`, `baseHeightOffset = 3.20` matching `SpireStalkerMonster`), added eerie shriek/chitin sound config in `MORPH_SOUND_BY_KIND`, and implemented custom combat abilities:
    - **`[E / LMB]` Talon Skewer (`SpireTalonSwipe`):** Alternating left/right front 5-talon spider-hand strikes (`52` dmg, `28`-stud range, `-18 HP` vs DeliveryVan).
    - **`[R]` Canopy Vault / Snatch (`SpireCanopyVault` / `SpireSnatch`):** Snatches and yanks nearby players (`<= 36` studs, `48` dmg, `LastThreatSource = "SpireStalker"`); otherwise launches into a massive airborne Canopy Spider Vault with a landing shockwave (`42` dmg / `-18 HP` van).
    - **`[Q]` Roar:** Pale bone-white sonic shockwave rings from its glowing face, forest tree shaking, startled crow flocks, and camera quake.
  - **Procedural 4-Leg Spider IK Piloting (`WristMenuController`, `SpireStalkerController`):** Kept `RootPart` synced in `BulkMoveTo` so all 19 skinned `Bone`s track cleanly, tagged piloted visuals with `ActiveSpireStalker` + `IsDevPiloted = true` (bypassing AI light provocation), tuned walk/sprint speeds (`26`/`68`), jump power (`58`), and 3rd-person orbit camera (`camBack = 42, focusHeight = 11.5`), and wired live IK overrides in `SpireStalkerController` for Talon Skewer slashes, double-pincer Snatch, Roar threat rearing, and airborne huntsman-spider leg splay + canopy leaf bursts.
- **Studio Paths Modified:** `ServerScriptService.Server.Services.WristService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{WristMenuController, SpireStalkerController}`.
- **Verification:** `loadstring` compile check passed (`3/3`); Play Solo verified AI `spirestalker spook`/`clear` via Wrist Admin `RunCmdr`, `Possess` (`controlled=SpireStalker, tagged=true, isPiloted=true, legIK=true, rootDelta=0.00, baseH=3.20`), HUD controls bar, `Attack` (`SpireTalonSwipe`), `Roar`, `Special` (`SpireCanopyVault`), clean `Release` (`visLeft=false, anchorLeft=false`), `screen_capture` visual verification (all 4 talons flush on factory floor), and **0 console errors**.

## 2026-11-30 — justhyne1205 (via Antigravity) — SpireStalker Animation Skinning Fix, Zero-Fling Forest Drag & Flashlight Frenzy Speed
- **Summary of Changes:**
  - **Fixed Frozen SpireStalker Animations (AI & Piloted):**
    - *AI Streaming + PreAnimation Fix (`SpireStalkerMonster`, `SpireStalkerController`, `SpireStalker` templates):* Set `ModelStreamingMode = Enum.ModelStreamingMode.Atomic` on both templates and spawned clones, removed the empty unused `AnimationController` (which was resetting `Bone.Transform` on `PreAnimation`), parented clones before tagging `ActiveSpireStalker`, and added `Workspace.DescendantAdded` + `0.35s` sweep retry binding in `SpireStalkerController` so StreamingEnabled can never skip binding.
    - *Piloted Motor6D Skinning Fix (`WristMenuController`):* Preserved `SpireStalker_BodyMeshMotor6D` and `SpireStalker_BodyMesh2Motor6D` with unanchored `BodyMesh`/`BodyMesh2` connected to anchored `RootPart` (moving only `rig.root.CFrame = rootCF`) so all 19 `RootPart` `Bone`s deform both skinned meshes at 60 FPS during piloting.
  - **Fixed Drag Fling & Map-Edge Void Drop (`SpireStalkerMonster`, `SpireStalkerController`):** Added `sampleSolidGround` (filtering to `Terrain` or `CanCollide = true` surfaces); during `Dragging`, SpireStalker checks 14 studs ahead and smoothly steers parallel along the forest edge instead of dragging victims off the map chunk into the void. Anchored the victim's `HumanoidRootPart` cleanly during drag (`vHrp.Anchored = true`, `PlatformStand = true`, zeroed velocities) so client physics can no longer fight server CFrames or accumulate fling impulse. On 15× `[E]` release (`_releaseVictim`), places the victim upright onto guaranteed solid ground with zeroed linear/angular velocity (plus client-side velocity/camera-offset reset in `SpireStalkerController`).
  - **Flashlight Frenzy Speed Boost on Shift 4+ (`SpireStalkerMonster`, `SpireStalkerController`):** Shining a flashlight/headlights on lethal Shift 4+ SpireStalker now triggers **`LightEnraged`** almost immediately (`LightExposure >= 0.22`, even mid-chase), boosting chase speed from `30` → **`48` studs/s** on foot (**`56` studs/s** vs van), firing `"FLASHLIGHT FRENZY!! KILL YOUR LIGHTS — IT'S SPRINTING!!"`, flaring `SpireFaceLight`, and accelerating the procedural 4-leg spider gait (`stepDuration = 0.105s`, `9.0–11.2`-stud high leg lifts).
- **Studio Paths Modified:** `ReplicatedStorage.Assets.Monsters.SpireStalker`, `Workspace.MonsterModels.SpireStalker`, `ServerStorage.Modules.Monsters.SpireStalkerMonster`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{WristMenuController, SpireStalkerController}`.
- **Verification:** `loadstring` compile check `3/3`; Play Solo + `screen_capture` visually confirmed live deformed 4-leg spider IK & crooked head-cock while piloted (`bmAnchored=false, m6=true, ac=false, legTransformChanged=true`); AI Play Solo verified `stream=Atomic, ac=false, m6=true, clientIK=true`, Flashlight Frenzy `speed=48.0`, anchored safe drag (`dragMoved=57.3`), and 15× `[E]` release with **`velMag=0.00, postDrift=0.00, groundBelow=true`** and **0 game script errors**.

## 2026-11-30 — justhyne1205 (via Antigravity) — SpireStalker Frustrated Van Retreat & Custom 5-Sound SFX Pack
- **Summary of Changes (`"The game part"`, `v689`):**
  - **Frustrated Van Retreat (`SpireStalkerMonster`, `SpireStalkerController`):** When a Shift 4+ enraged SpireStalker's target escapes into `DeliveryVan`, approaching within `18.5` studs triggers a 3-beat `VanRetreat` sequence:
    1. **Roar (`0.00–1.05s`):** Halts facing the cab, rears both front 5-talon spider arms skyward, flares `SpireFaceLight`, and roars at the van (`"THE SPIRESTALKER ROARS AT THE VAN!!"`).
    2. **Single Damaging Van Slam (`1.05s`):** Slams both front talon hands violently downward onto the van **once** (`-18%` `VanHealth`, `+28` `DmgBody`, `ApplyImpulse` rock, metallic crunch SFX, sparks burst, and cab camera shake).
    3. **Stare-Down → TreeLeap (`2.30s`):** Glares briefly at the cab before explosively leaping up into the canopy and despawning (`32s` cooldown).
  - **Dedicated SpireStalker Audio System & 5 Custom Synthesized WAVs (`Assets/SpireStalker/audio/*`, `ReplicatedStorage.Assets.Sounds.SpireStalker`, `MonsterMorph.Roar_SpireStalker`, `SpireStalkerController`, `WristService`):** Removed all reused CreepyCrawlie bug-chatter audio from SpireStalker. Synthesized 5 original custom WAVs via `generate_spire_audio.py`: `SpireStalker_Roar.wav` (visceral chaotic-glottal shriek-roar pitched ~7% deeper than reference), `SpireStalker_Step.wav` (louder heavy earth-thud footsteps), `SpireStalker_JointCreak.wav` (hollow woody skeletal snaps), `SpireStalker_VanSlam.wav` (dissonant metallic van crunch), and `SpireStalker_TreeLeap.wav` (launch push + branch snaps + leaves). Created `ReplicatedStorage.Assets.Sounds.SpireStalker.{Roar, Step, JointCreak, VanSlam, TreeLeap}` + `MonsterMorph.Roar_SpireStalker` with distinct deep-thud / non-CreepyCrawlie active fallbacks ready for 1-click asset-ID swap once uploaded to Roblox.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.Sounds.SpireStalker` (created), `ReplicatedStorage.Assets.Sounds.MonsterMorph.Roar_SpireStalker` (created), `ServerStorage.Modules.Monsters.SpireStalkerMonster`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.SpireStalkerController`, `ServerScriptService.Server.Services.WristService`.
- **Verification:** `loadstring` compile check `3/3`; Play Solo verified full `VanRetreat` timeline (`1_VAN_ROAR` → `2_VAN_SLAM hp=100->82 dmgBody=28` → `3_TREE_LEAP hpStill=82` → `4_DESPAWNED active=false`) with **0 console errors**.

## 2026-11-30 — justhyne1205 (via Antigravity) — Wired Uploaded Custom SpireStalker Audio Assets (`v690`)
- Assigned all 5 uploaded custom SpireStalker audio asset IDs into `ReplicatedStorage.Assets.Sounds.SpireStalker`, `ReplicatedStorage.Assets.Sounds.MonsterMorph.Roar_SpireStalker`, `SpireStalkerController.SPIRE_FALLBACK_SFX`, and `WristService.MORPH_SOUND_BY_KIND.SpireStalker` (all at clean `PlaybackSpeed = 1.0`, zero distortion mud):
  - `Roar` / `Roar_SpireStalker`: `rbxassetid://138299756689842`
  - `Step`: `rbxassetid://101062873497448`
  - `JointCreak`: `rbxassetid://109799169444765`
  - `VanSlam`: `rbxassetid://117786614232695`
  - `TreeLeap`: `rbxassetid://84408344277906`
- Updated `WristService:playServerMonsterSound` so piloted `[Q]` Roar plays the pure custom `SpireStalker_Roar` audio cleanly, `[E/LMB]` Attack layers `SpireStalker_VanSlam`, and `[R]` Special layers `SpireStalker_TreeLeap`.
- **Verification:** `loadstring` passed (`SpireStalkerController=OK`, `WristService=OK`); verified all 6 `Sound` instances in `ReplicatedStorage.Assets.Sounds` hold the exact uploaded `rbxassetid://` IDs.

## 2026-12-01 — Antigravity — Ceiling Drop-Cage Contracts, Directional Burn/Crack/Rust Physics & Karnabo/Fog/Mothman (`The game part`)
- **Summary of Changes:**
  - **Blender 5.3 Models & Studio Prefabs (`e:\Documents\P.A.R.A.L.L.A.X\ContractCages\`, `ReplicatedStorage.Assets.ContractCages.ContractCageTemplate`, `ReplicatedStorage.Assets.Monsters.Monster16_Karnabo`):** Modeled & exported segmented wrought-iron cages (`Cage_Tier_1..5`), detachable `Cage_Connector`, `Chain_Link`, and `Polaroid_Frame` in Blender 5.3 with `1024×1024` PBR atlas + QA render; mirrored 1:1 in `ContractCageTemplate` and built `Monster16_Karnabo` (folklore grey-brown humanoid with segmented curved proboscis trunk and reactive eyes).
  - **Drop-Cage Drafting & Directional Sequences (`ContractDefs`, `ContractService`, `ContractController`, `NetDefs`, `TetherGrabService/Controller`):**
    - Rapid archway ceiling drop (`X=-39, Y=38.8->6.35, Z=272.4`) with `MaxPicks + 2` cages scaling per shift (`1/3`, `2/4`, `3/5`), readable Front/Back `SurfaceGui` Polaroids, glowing aura, and PDA Tether / click claiming.
    - Selected Polaroids burn **top → bottom** in green fire, cages crack **bottom → top**, and Polaroids pin onto `DeliveryVan.ContractCorkboard`. Unselected Polaroids burn **bottom → top**, `CageConnector` withers & snaps so cages fall to the floor, and cages rust/wither **top → bottom** within 5s.
  - **Contract Gameplay (`KarnaboMonster`, `MonsterService`, `ShiftService`, `dropcontracts` Cmdr):** Added `Karnabo` (neutral roadside pedestrian provoking on stare/flashlight/ram/gunshot), `IntoTheFog` (thick `Atmosphere` + Mothman/Crawlie fog spawns), `MothmanOmen` (perched `Monster15_Mothman` vision distortion + whispers until spotted), and `ContractPayoutMult` scaling in `ShiftService`.
- **Verification:** `ALL_13_CONTRACT_SCRIPTS_COMPILED_OK`; Play Solo QA verified `CONTRACT_QA_GREEN shift1=3 fallenY=2.20 cleaned=true shift2=4 maxPicks=2`, `DeliveryVan.ContractCorkboard.PinnedPol_1`, and `0` game script errors in `get_console_output`.

## 2026-12-01 — Antigravity — Monster16_Karnabo Watertight ToS-Safe Overhaul, 19-Joint Rig & Procedural Animation (`The game part`)
- **Summary of Changes:**
  - **Watertight & 100% ToS-Safe Organic Model (`ReplicatedStorage.Assets.Monsters.Monster16_Karnabo` & `Workspace.MonsterModels.Monster16_Karnabo`):** Rebuilt `Monster16_Karnabo` (`229` parts, `5.18 × 7.14 × 4.09` studs, `MinY = 0.000`) using `Block` `Part` + `SpecialMesh(MeshType=Sphere)` ellipsoids and overlapping `addCapsule` limb/trunk segments (`0` joint gaps). Removed all chest bumps/warts completely and dressed the upper torso in a unified tattered dark-burlap shoulder poncho + diagonal sash (`Fabric`), with smooth curved brow arches, glowing recessed eyes, floppy ears, wiry scalp hair, seamless 5-segment ringed trunk + flared lamprey mouth, 5-fingered clawed hands, and 4-toed bow-legs.
  - **19-`Motor6D` Rig, `AnimSaves` & 60 FPS Procedural Animator (`KarnaboController`, `ControllerList`, `KarnaboMonster`, `MonsterService`, `BioSalvageDefs`, `spawnkarnabo`):** Rigged `19` `Motor6D` joints (`RootJoint`, `Neck`, `TrunkJ1..5`, `Shoulder/Elbow/WristL/R`, `Hip/Knee/AnkleL/R`) with `OrigC0` attributes and `5` `AnimSaves` `KeyframeSequence`s (`Idle`, `Walk`, `Suspicious`, `Roar`, `RunAttack`). Added 4-stage AI (`Idle`/`Walk` → `Suspicious` → `Roar` → `Chase`/`Attack`) with headshot crits, `$165` `Karnabo` BioSalvage corpse drops (`Part_OcularGlobe`, `Part_SeveredClaw`), and 60 FPS `Motor6D.C0` procedural animation (including left-arm trunk cradling).
- **Verification:** `loadstring` compile check passed (`0` errors across all 7 scripts); 2 close-up Studio `screen_capture`s confirmed watertight silhouette and clean ToS-safe chest; Yggdrasil Live Preview (`karnabo_overhaul_preview.html`) streamed; Play Solo `spawnkarnabo` spawned `Workspace.Karnabo_Cmdr` (`state=Walk`, `motors=19`, `animating=true`) with `0` game script errors in `get_console_output`.



## 2026-12-01 — justhyne1205 (via Antigravity) — Forest, Roadside, Grass, Lighting, Ambience & Live `ForestQuality` Setting Overhaul (`v722`)
- **Summary of Changes (`"The game part"`, `v722`):**
  - **Live `ForestQuality` Setting (`Low` | `Medium` | `High` | `Ultra`, default `"High"`):** Added persisted player setting across `DataService`, `WristService`, and `WristMenuController` (**Wrist PDA `[M]` → Settings** tab live cycle button) scaling foliage density, wind sway, ground mist, skittering leaves, headlight dust motes, multi-layer treeline occlusion, and storm puddle rain-ripples with zero rejoin needed.
  - **Custom Blender 3D Forest Asset Pack & Studio Prefabs (`Assets/ForestOverhaul/*` → `ReplicatedStorage.Assets.Forest`):** Modeled, UV-unwrapped, matte-textured, preview-rendered, and exported `.blend`, PBR maps, and `.fbx`/`.glb` packs (`ForestPack1_Trees`, `ForestPack2_Foliage`, `ForestPack3_Props`), and populated 11 game-ready prefabs in `ReplicatedStorage.Assets.Forest` (`Tree_HorrorPine_Sagging`, `Tree_GnarledOak_Mossy`, `Tree_SnappedHollow_Lichen`, `Tree_DeadwoodSpire_Bent`, `Foliage_GrassTuft_3D`, `Foliage_WoodlandFern`, `Foliage_BriarShrub_Dark`, `Prop_MossyBoulder_Cluster`, `Prop_FallenLog_ShelfFungi`, `Prop_BarbedFence_Rusted`, `Prop_TrailSign_Weathered`).
  - **Roadside, Terrain, Lighting & Audio Upgrades (`MapService`, `ChunkBuilder`, `MaterialService`, `Lighting`, `AudioController`):**
    - Upgraded procedural highway chunks & `StartAreaForest` with wet gravel/mud shoulders, white reflective road guide posts, glossy non-colliding wet puddles, non-colliding endless dark pine-ridge backdrop silhouettes, mud/pine-needle ground patches, 3 matte PBR `MaterialVariant`s (`ForestPineNeedleMud`, `ForestDampGrass`, `ForestGnarledBark`), and gentle 1–3 stud dirt berms.
    - Tuned cold moonlit-slate `Atmosphere` (`Density = 0.345`, `Haze = 2.25`, `Glare = 0.18`) and added subtle volumetric light cones to `DeliveryVan` headlights, streetlamps, and porch lights.
    - Added living night-forest audio (`ForestBranchRustle`, `StormWindGusts`, `ForestNightCrickets`) in `AudioController` that cuts dead silent whenever **SpireStalker** or **Colossal Chaser** is active nearby.
  - **Client Foliage, Wind Sway & Weather VFX (`ForestAtmosphereController`, `ControllerList`):** Built distance-culled pooled 3D grass/ferns/briar shrubs & Ultra treeline occlusion (`badCollide = 0` across all 10 client sub-folders), unified storm-reactive wind wave swaying + interactive SpireStalker branch sway & leaf bursts, low rolling ground mist ribbons, skittering dead leaves, headlight dust motes, and storm puddle rain-ripples (explicitly zero wildlife silhouettes, glowing animal eyes, or ambient crows).
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.Forest` (11 prefabs), `MaterialService.{ForestPineNeedleMud, ForestDampGrass, ForestGnarledBark}`, `Lighting.ForestNocturnalAtmosphere`, `ServerScriptService.Server.Services.{DataService, WristService, MapService}`, `ServerStorage.Modules.ChunkBuilder`, `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{ForestAtmosphereController (created), WristMenuController, AudioController, WildlifeAmbianceController, RainController}`.
- **Verification:** `loadstring` passed `10/10`; Play Solo verified live `Low` (`0` foliage) → `Medium` (`34/16/8`) → `High` (`68/28/14` + mist/leaves/dust) → `Ultra` (`108/44/22` + `14` occlusion trees + headlight dust + storm ripples), `bad=0` collision/query/shadow safety on all client pools, SpireStalker audio silence cut (`ForestNightCrickets -> 0.000`), visual `screen_capture` QA on open highway (`Low` vs `Ultra`), and **0 game script errors** in `get_console_output`.



## 2026-12-02 — justhyne1205 (via Antigravity) — Fixed Tree Pop-In & Forest Lag (~8× Part Reduction, Zero Client Tree Popping & 256-Stud Min Streaming) (`v724`)
- **Summary of Changes (`"The game part"`, `v724`):**
  - **Eliminated Client Tree Pop-In (`ForestAtmosphereController`):**
    - Removed `UltraTreelineOcclusionPool` (`UltraTreelineCount = 0`, `MAX_ULTRA_TREELINE_POOL = 0`) which was teleporting 145-part pine trees 24–162 studs in front of the moving van. All trees are now permanently placed in world chunks ahead of the van.
    - Baked each foliage pool slot's random scale **once at pool build** (removed per-recycle `BasePart.Size` writes that were triggering spatial-hash rebuild stutters), throttled wind-sway to **30 Hz**, capped canopy sway to the nearest `9–12` trees within `96` studs, and biased fast-driving grass/fern/briar recycling far ahead into the fog (`58–138` studs forward, max `3` slots/frame).
  - **~8× Forest Part-Count Reduction (`ReplicatedStorage.Assets.Forest`, `ChunkBuilder`):**
    - Rebuilt overly dense prefabs cleanly while keeping the dark horror silhouettes: `Tree_HorrorPine_Sagging` (`145 -> 16` parts, `Atomic`), `Tree_GnarledOak_Mossy` (`44 -> 12` parts, `Atomic`), `Tree_DeadwoodSpire_Bent` (`35 -> 9` parts, `Atomic`), `Tree_SnappedHollow_Lichen` (`29 -> 9` parts, `Atomic`), `Prop_BarbedFence_Rusted` (`40 -> 8`), `Foliage_GrassTuft_3D` (`15 -> 5`), `Foliage_WoodlandFern` (`14 -> 5`), `Foliage_BriarShrub_Dark` (`27 -> 6`).
    - Slimmed `ChunkBuilder.BuildPineRidgeSegment` (`29 -> ~13` parts/segment) and restricted custom multi-part trees to visible Rings 1–2 (keeping deep Ring 3+ single-part silhouettes).
  - **Distant Tree Streaming (`Workspace.StreamingMinRadius`):** Raised `Workspace.StreamingMinRadius` from **`64` → `256`** so complete `Atomic` trees always stream in deep inside the dark fog long before the player reaches them.
- **Verification:** `loadstring` compile check passed; Play Solo confirmed `ProceduralMap` custom tree parts dropped from `~28,000+` → **`3,562`**, `StartAreaForest` dropped from `6,883` → **`835`**, `ClientForestAtmosphere` dropped from `4,557` → **`593`**, `ultraTrees = 0`, `FARTHEST_LOADED_TREE = 1,176 studs`, live `Low`/`Medium`/`High`/`Ultra` switching, `screen_capture` visual QA, and **0 console errors**.

## 2026-12-02 — justhyne1205 (via Antigravity) — Reverted Prefab Simplification (Restored Full v722 Forest Assets & Ultra Density, Kept ONLY Tree Pop-In Fix) (`v726`)
- **Summary of Changes (`"The game part"`, `v726`):**
  - **Restored All 11 Original Detailed v722 Forest Prefabs (`ReplicatedStorage.Assets.Forest`):** Completely undid the v724 part-reduction prefab rebuild (which had caused sideways trees via a rotated `Cylinder` `PrimaryPart` and primitive-looking foliage). Restored exact original upright models: `Tree_HorrorPine_Sagging` (`159` parts, 11 downward-drooping bough tiers), `Tree_GnarledOak_Mossy` (`44` parts), `Tree_DeadwoodSpire_Bent` (`35` parts), `Tree_SnappedHollow_Lichen` (`29` parts), `Foliage_GrassTuft_3D` (`15` parts / 14 blades), `Foliage_WoodlandFern` (`14` parts), `Foliage_BriarShrub_Dark` (`27` parts with `Prop_BrambleBush_Dead` core), `Prop_BarbedFence_Rusted` (`40` parts), `Prop_TrailSign_Weathered` (`9` parts), `Prop_MossyBoulder_Cluster` (`4` PBR MeshParts), and `Prop_FallenLog_ShelfFungi` (`11` parts with PBR log + shelf mushrooms).
  - **Restored Original Tree, Ridge & Foliage Density (`ChunkBuilder`, `ForestAtmosphereController`):** Restored original `BuildPineRidgeSegment` spire counts, Ring 1–3 custom tree placement (`0.52` Ring 1–2 / `0.24` Ring 3), and original `ForestAtmosphereController` foliage pool sizes (`Medium` `34/16/8`, `High` `68/28/14`, `Ultra` `108/44/22`, `MIST_RIBBON_COUNT = 10`, `SKITTER_LEAF_COUNT = 18`, `PUDDLE_RIPPLE_COUNT = 16`, canopy sway radius `148` studs).
  - **Kept ONLY the Close-Range Tree Pop-In Fix:** Kept `UltraTreelineCount = 0` / `MAX_ULTRA_TREELINE_POOL = 0` (eliminating client-side trees teleporting 24–162 studs in front of the player), set `ModelStreamingMode = Enum.ModelStreamingMode.Atomic` on all 4 original `Tree_*` models, raised `Workspace.StreamingMinRadius = 320` (`StreamingTargetRadius = 1024`), and retained zero-stutter baked foliage scale & ahead-in-fog foliage recycling.
- **Verification:** `loadstring` passed (`ChunkBuilder`, `ForestAtmosphereController`); Play Solo confirmed `548` custom trees loaded out to **`1,818` studs** with **`0` sideways trees**, `UltraTreelineOcclusionPool = 0`, `StreamingMinRadius = 320`, live `Medium` (`34/16/8`) → `High` (`68/28/14`) → `Ultra` (`108/44/22`) scaling, `0` collidable/queryable client foliage parts, close-up `screen_capture` visual QA confirming upright drooping pines + lush grass/ferns/briars, and **0 game script errors** in `get_console_output`.

## 2026-12-02 — justhyne1205 (via Antigravity) — Fixed 3rd-Person Van Chase Camera Jolts & Pushed Grass/Decoration Spawn Range Deep Into Fog (`v728`)
- **Summary of Changes (`"The game part"`, `v728`):**
  - **Fixed 3rd-Person Van Chase Camera Weird Movement (`VanController`):**
    - Fixed occlusion raycast (`computeSafeChaseDist`) that was starting inside the cargo bay (`anchorPos`) and hitting unanchored `DeliveryBox`es tumbling inside the van (parented directly to `workspace` with `CanQuery = true`), as well as thin streetlamp poles/non-colliding parts — causing sudden zoom-in snaps toward the rear bumper and snap-backs. Now starts the ray above the van roof (`Y + 8.0`), uses `RespectCanCollide = true`, excludes `DeliveryVan`, `CurrentCamera`, all players, all `DeliveryBox`es, and ignores transparent/thin poles (`< 2.8` studs).
    - Replaced world-space `chaseCurrentPos:Lerp` (which caused speed- and FPS-dependent forward/backward rubber-banding) with a **van-locked relative offset arm** using frame-rate-independent exponential smoothing (`1 - math.exp(-dt * rate)`) on `chaseYaw`, `chaseAnchorY`, `chaseSpeedPull`, and `chaseCurrentDist`, bound cleanly via `RunService:BindToRenderStep` at `Camera + 2` (before `VanDamageShakePost`) in both seated and remote-drive chase cameras.
  - **Eliminated Close-Range Grass & Decoration Pop-In (`Workspace`, `ReplicatedStorage.Assets`, `ForestAtmosphereController`):**
    - Raised `Workspace.StreamingMinRadius` from **`320` → `512`** (`StreamingTargetRadius = 1024`) and set `ModelStreamingMode = Enum.ModelStreamingMode.Atomic` on all 4 custom forest storytelling props (`Prop_MossyBoulder_Cluster`, `Prop_FallenLog_ShelfFungi`, `Prop_BarbedFence_Rusted`, `Prop_TrailSign_Weathered`) plus all 6 `HorrorKit_Houses` and `Landmark_*` models so every roadside decoration, house, and roadblock streams intact far beyond the `210`-stud fog horizon.
    - Expanded `ForestAtmosphereController` foliage generation range deep into the dark fog (`Medium: 165–235 studs [48/20/12]`, `High: 185–280 studs [96/38/20]`, `Ultra: 205–325 studs [156/60/30]`), with immediate behind-camera culling (`> 72` studs behind while moving/driving) and roadside forward-corridor fog recycling so newly spawned 3D grass tufts, ferns, and briar shrubs NEVER pop in inside the headlight beams (wind-sway remains bounded to `92–104` studs for zero extra CPU on distant static fog tufts).
- **Verification:** `loadstring` passed (`VanController`, `ForestAtmosphereController`); Play Solo highway driving QA with 4 `DeliveryBox`es inside the van confirmed rock-steady 3rd-person chase cam (`minD = 34.29`, `maxD = 35.27`, `maxJump = 0.098 studs`, `jumpCount = 0`), `246/246` active Ultra foliage slots with all `36` recycled driving slots spawning at **`211–328` studs** ahead (`0` pop-ins under `160` studs), `StreamingMinRadius = 512`, `Atomic` on all 14 forest/house/landmark models, `screen_capture` visual QA, and **0 console errors**.


## 2026-12-02 — justhyne1205 (via Antigravity) — Medium-Only ForestQuality Optimization (`-63%` Rendered Parts & `-98.6%` Shadow Casters vs High; High/Ultra Untouched) (`v738`)
- **Summary of Changes (`"The game part"`, `v738`):**
  - **Root Cause of `Medium` Feeling Almost as Heavy as `High`:** `ForestAtmosphereController` was rendering 100% of all streamed `ForestCustomTree` parts (`159`-part `Tree_HorrorPine_Sagging` including `69` `CanopySway_Tip_*` micro-tips per pine, even `> 255` studs deep behind `FogEnd = 210`), 100% of tree/prop/berm shadow casters, and running `60 Hz` foliage raycast recycling (`spawnBudget = 24`) identically on `Medium` and `High`.
  - **Medium-Only Client LOD & CPU Throttling (`StarterPlayer.StarterPlayerScripts.Client.Controllers.ForestAtmosphereController`):**
    - **Far-Fog LOD Culling (`4 Hz` sweep with hysteresis, `Medium` ONLY):** Hides `CanopySway_*` on `ForestCustomTree` models beyond `255–275` studs (safely past `FogEnd = 210` for zero pop-in) and hides non-colliding `ForestStoryProp` sub-parts beyond `220–240` studs.
    - **Pine Micro-Tip Trim (`Medium` ONLY):** Hides `CanopySway_Tip_*` (`69` outer tip sub-parts per `Tree_HorrorPine_Sagging`) while keeping all `69` main `CanopySway_Bough_*`, `CrownSpire`, trunks, and roots visible so the horror pine silhouette stays intact.
    - **Close-Only Shadows (`Medium` ONLY):** Keeps `ForestCustomTree` & `ForestStoryProp` `CastShadow` enabled strictly within `135–155` studs (nearby headlight/moonlight shadows) and disables `ForestBerm` `CastShadow` (`0` berm shadows while keeping dirt berms visible). All `OrigCastShadow` & `LocalTransparencyModifier` states restore 100% losslessly when switching back to `High` or `Ultra`.
    - **Leaner `Medium` Foliage Pool & `12 Hz` Recycling:** Tuned `Medium` pool to `28` Grass / `10` Ferns / `5` Briars (`Radius = 225`, `MinSpawnDist = 165` — still strictly inside the dark fog band) and throttled `Medium` foliage recycling to `12 Hz` (`spawnBudget = 8/6/4`), skipping `findActiveSpireWorldInfo()` when `EnableWindSway == false`.
    - **`Low`, `High`, and `Ultra` Presets Left 100% Untouched.**
- **Studio Paths Modified:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.ForestAtmosphereController` (saved as `v738`).
- **Verification:** `loadstring` passed (`COMPILE_OK`); Play Solo highway benchmark confirmed `Medium` vs `High`: visible tree parts `14,408 -> 5,891` (`-59%`), tree shadow casters `1,442 -> 21` (`-98.5%`), story prop parts `1,225 -> 53` (`-95.7%`), berm shadows `131 -> 0` (`-100%`), active foliage parts `2,358 -> 652` (`-72.4%`) — **`-62.9%` total rendered forest parts & `-98.6%` shadow casters** — with exact `100%` lossless restoration switching `Medium -> High -> Ultra`, visual `screen_capture` QA on open highway, and **0 game script errors** in `get_console_output`.


## 2026-12-02 — justhyne1205 (via Antigravity) — Shared Team Obsidian Vault Added to GitHub (`Vault/`)
- **Summary of Changes:**
  - Added the complete **Graveyard Express Obsidian Knowledge Vault** (`45` interlinked Markdown notes, `0` broken links, `0` orphans) directly inside `Horrorr-Game/Vault/` so every teammate gets the full wiki, rules/gotchas, architecture index, 20 monster bibles, Blender/VFX/Lighting craft bibles, and interactive Kanban `Sprint Board.md` on their next `git pull`.
  - Updated `.gitignore` to ignore personal Obsidian UI state, themes, caches, and third-party plugin JS binaries (`Vault/.obsidian/workspace*.json`, `appearance.json`, `community-plugins.json`, `hotkeys.json`, `graph.json`, `cache`, `plugins/`, `themes/`) so teammates never encounter tab/layout merge conflicts while keeping all `Vault/**/*.md` notes and shared `templates.json`/`types.json`/`core-plugins.json` tracked cleanly.
  - Updated `README.md`, `GEMINI.md`, and `CLAUDE.md` together so both Antigravity and Claude teammates read and maintain `Vault/` consistently.
- **Repository Files Added/Modified:** `Vault/` (`45` notes + shared `.obsidian` templates/types/core-plugins configs), `.gitignore`, `README.md`, `GEMINI.md`, `CLAUDE.md`, `DEVLOG.md`.
- **Teammate Setup:** Pull `Horrorr-Game` → open Obsidian → **Open folder as vault** → select `Horrorr-Game/Vault`. Optional recommended free community plugins: **Dataview** (leave JS queries OFF), **Kanban**, and **Tasks**.


## 2026-12-02 — Riplatki (via Antigravity) — Subtle Edge Fisheye / Wide-Angle POV Lens Effect (`v740`)
- **Summary of Changes (`"The game part"`, `v740`):**
  - Added a two-part optical edge fisheye lens effect to `AtmosphereCameraController` inside `HorrorAtmosphereOverlay` (`DisplayOrder = -5`, strictly beneath HUDs) and the `Camera - 8` / `Camera + 8` strip-and-apply pipeline:
    - **3D Wide-Angle Peripheral Perspective:** Smooth `+8.0°` `FISHEYE_FOV_ADD` via `smoothFisheyeFov` (clamped `<= 112°`), automatically ramping to `0` while `CombatIsAiming == true`, respecting `SettingFisheye ~= false`, and leaving `Scriptable` cameras untouched.
    - **Baked Brown-Conrady Barrel-Curved `EditableImage` Layers (`384×216`, generated once on boot):** `FisheyeLensVignette` (`ZIndex = 1`, radial elliptical vignette + soft rounded corner curvature, breathing dynamically with threat/fatigue/speed) and `FisheyeBarrelCurvature` (`ZIndex = 3`, edge-weighted curved scanlines with `FISHEYE_BARREL_K = 0.24` + subtle outer-edge chromatic rim), with graceful fallback to the original 4-frame vignette/scanlines if `CreateEditableImage` is unavailable.
- **Studio Paths Modified:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.AtmosphereCameraController` (saved as `v740`).
- **New Dependencies / Attributes:** Optional `LocalPlayer` attribute `SettingFisheye` (defaults to enabled when `~= false`).
- **Verification:** `loadstring` compile check passed (`COMPILE OK`); Play Solo verified `HorrorAtmosphereOverlay` (`DisplayOrder = -5`), `FisheyeLensVignette` (`Visible = true`, `ImageTransparency = 0.29`), `FisheyeBarrelCurvature` (`Visible = true`, `ImageTransparency = 0.10`), `FieldOfView = 78.00` at `SettingFOV = 70` with `LookDot = 1.00000` (zero aim drift), visual `screen_capture` QA, and **0 game console errors** in `get_console_output`.


## 2026-12-02 — Riplatki (via Antigravity) — Sleek 3-Slot Hotbar & Unified Misc Carry Slot (`v741`)
- **Summary of Changes (`"The game part"`, `v741`):**
  - **Smaller, Sleeker `StarterGui.PixelGame_Hotbar` (`744×76` 6-slot → `336×58` 3-slot, `SliceScale = 1.0`):**
    - Removed unused Cargo (`Slot_2`) and Wrist PDA (`Slot_4`) slots and consolidated into 3 clean bottom-center cards (`Slot_1`, `Slot_2`, `Slot_3`) with clickable `ClickHit` overlays and non-wrapping `Arcade`/`Code` labels (`TextWrapped = false` before `TextScaled = true`).
  - **Unified Misc Slot & Keybind Consolidation (`HotbarController`, `CombatService`):**
    - **`[1]` Flashlight:** Toggles Flashlight (`FlashlightToggle`).
    - **`[2]` Primary Weapon (`WeaponSlot1`):** Equips/holsters primary weapon or utility (`CombatAction: Equip, 1`).
    - **`[3]` Unified `MISC` Slot:** Merges `WeaponSlot2`, `JerrycanCharges`, `PepperSprayCharges`, active carried physical items (`CarryingShopItem`, `CarryingCorpse`, `CarryingPackage`), and `BioPouchCount` into one carry-all slot; `[3]` / LMB uses/equips/drops the active misc item, and **`[4]` / RMB** cycles between carried misc items when holding multiple (`3 (1/N)` indicator), while `[Q]` Quick-Swap continues to work.
    - Updated `CombatService` Slot 1/2 purchase notification text to reference `[Key 2]` (Weapon Slot) and `[Key 3]` (Misc Slot).
- **Studio Paths Modified:** `StarterGui.PixelGame_Hotbar`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.HotbarController`, `ServerScriptService.Server.Services.CombatService` (saved as `v741`).
- **Verification:** `loadstring` compile check passed (`COMPILE OK: HotbarController`, `COMPILE OK: CombatService`); Play Solo verified `HotbarRoot` (`Visible = true`, `Size = 336×58`, `SlotCount = 3`), `Fits = true` on all labels (`Slot_1` `BASIC LIGHT`, `Slot_2` `WEAPON`, `Slot_3` `JERRYCAN`), visual `screen_capture` QA, and **0 game console errors** in `get_console_output` before saving (`v741`).


## 2026-12-02 — Riplatki (via Antigravity) — PEAK-Style Survival Health & Status Bar (`Weight`, `Hunger`, `Thirst`, `Fear`) (`v744`)
- **Summary of Changes (`"The game part"`, `v744`):**
  - **Shared Config (`ReplicatedStorage.Shared.StatusEffectDefs` & `NetDefs.StatusEffectsState`):**
    - Fixed category ordering (`Weight → Hunger → Thirst → Cold → Injury → Fear → Other`), exact reference color/diagonal-hatch palette, `clamp(B + U - D*(1 - R), 0.2*B, 1.5*B)` max-HP math, `clamp(1 - (burden - speedBuff), 0.65, 1.15)` speed burden math, and size-scaled item weight tables across Weapons (`Flare 3` → `Sniper 22`), VanModules (`Camera 5` → `SpikedBumper 34`), ChuteShop items (`PepperSpray 2` → `Engine/Armor/Generator 28`), Flashlights, Jerrycans (`8/charge`), Specimen Pouch (`2/part`), Parcels, Monster Corpses (`30`), and volume-scaled Tether grabs.
  - **Server Authority (`ServerScriptService.Server.Services.StatusEffectService` + hooks):**
    - Computes live `Weight` from carried/equipped/tethered items, advances `Hunger` & `Thirst` during `ShiftPhase == "Active"` (slowly recovering at Depot; `RAD-COLA VENDING` relieves `-25` Hunger / `-65` Thirst), reads live `Fear` from `BioSalvageService`, smoothly drains excess HP over `1.5s` when debuffs lower `EffectiveMax`, and applies `StatusSpeedMult` inside `SprintService`.
    - Tracks external `BaseMaxHealth` increases (`ShopService`, `MonetizationService`, `Item_MedkitCase` `+25` & clears `Injury`) and replicates `TetherItemVolume`/`TetherItemId` from `TetherGrabService`.
  - **Client UI (`StarterPlayer.StarterPlayerScripts.Client.Controllers.HealthBarController` → `PlayerGui.PixelGame_Health`):**
    - Fixed `336×54` rounded bar docked above `PixelGame_Stamina`, dimming to `60%` opacity when clean.
    - Renders green current HP (amber/red at low HP), dark teal missing HP, `1.5s` flashing orange cap drain, white `EffectiveMax` marker, right-stacked diagonal-hatched debuff chunks (max 6 + gray `+N` overflow, min `8px`), cyan Capacity Buff cap, Shield outline on Resistance, baked `16×16` pixel icons above each chunk with hover/tap tooltips, and compact `SLOWED X% | ...` summary line.
- **Studio Paths Created/Modified:** `ReplicatedStorage.Shared.NetDefs`, `ReplicatedStorage.Shared.StatusEffectDefs`, `ServerScriptService.Server.Services.StatusEffectService`, `ServerScriptService.Server.Core.ServiceList`, `SprintService`, `TetherGrabService`, `ChuteShopService`, `ShiftService`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.HealthBarController`, `ControllerList` (saved as `v744`).
- **Verification:** `loadstring` compile check passed on all 10 scripts (`COMPILE OK`); Play Solo verified startup `BaseMax=125 EffMax=123 SpeedMult=0.968 Wt=8`, multi-debuff test (`Sniper` + `BearTrap` + `Jerrycan` = `Wt=44`, `Hunger`, `Thirst`, `1.5s` smooth drain `123.0 -> 112.2 -> 93.7`, `SpeedMult=0.741`), `Client` UI (`Vis=true`, `HP 106 / 107`, hatched segments + icons), visual `screen_capture` QA, and **0 game console errors** in `get_console_output` before saving (`v744`).


## 2026-12-02 — Riplatki (via Antigravity) — Persistent Uncapped Hunger & Thirst (`v746`)
- **Summary of Changes (`"The game part"`, `v746`):**
  - Removed automatic between-shift recovery on `Hunger` and `Thirst` in `StatusEffectService` so both persist after finishing a shift until actively relieved (e.g., Rad-Cola Vending Machine).
  - Removed the `100` severity clamp and per-effect `MaxPenalty` caps (`math.huge` in `StatusEffectDefs`, raised `MaxSpeedPenalty = 0.25`) so Hunger & Thirst keep climbing past `100` (still safely floored globally by `MIN_MAX_HP_RATIO = 0.20 * BaseMax`).
- **Studio Paths Modified:** `ReplicatedStorage.Shared.StatusEffectDefs`, `ServerScriptService.Server.Services.StatusEffectService` (saved as `v746`).
- **Verification:** `loadstring` compile check passed (`COMPILE OK`); Play Solo verified `ShiftPhase=Prep | BaseMax=125 EffMax=55 | Hunger=160 Thirst=140 SpeedMult=0.700` (zero decay in Depot, uncapped past `100`) with **0 game console errors** in `get_console_output` before saving (`v746`).


## 2026-12-02 — Riplatki (via Antigravity) — Field Utility Backpack (`Item_FieldBackpack`) & Dynamic Carry Caps (`v746`)
- **Summary of Changes (`"The game part"`, `v746`):**
  - **3D Model & ChuteShop Item (`ReplicatedStorage.Assets.ChuteShop.ItemTemplates.Item_FieldBackpack`, `ChuteShopDefs`, `ChuteShopService`):**
    - Built a 14-part stylized Field Utility Backpack (olive canvas pack, leather straps, brass buckles, side utility pouches, bedroll, side-clipped specimen containment tube) always stocked in `ItemsGearRackBay` (`$95`), welding onto the player's back (`EquippedFieldBackpack`) when purchased and persisting across respawns.
  - **PEAK-Style Capacity vs. Weight Trade-Off (`BioSalvageDefs`, `BioSalvageService`, `CombatService`, `SalvageService`, `StatusEffectService`, `BioSalvageController`, `HotbarController`):**
    - **Without the Field Backpack:** Specimen carry is capped at **`1–2`** (`2` unarmed, `1` when carrying a primary weapon in `WeaponSlot1`), Weapons/Gear at `2`, Jerrycans at `1`, Pepper Spray at `3`.
    - **With the Field Backpack:** Expands Specimen cap to **`8`**, unlocks a **3rd Weapon/Gear Slot (`WeaponSlot3`)** accessible in the `MISC` hotbar slot & `[Q]` Quick-Swap, raises Jerrycan cap to **`3`** and Pepper Spray cap to **`6`**, while adding `+6` base bag weight plus the weight of stowed Slot 3 gear/specimens/jerrycans.
- **Studio Paths Created/Modified:** `ReplicatedStorage.Assets.ChuteShop.ItemTemplates.Item_FieldBackpack`, `BioSalvageDefs`, `ChuteShopDefs`, `StatusEffectDefs`, `ChuteShopService`, `BioSalvageService`, `CombatService`, `SalvageService`, `StatusEffectService`, `BioSalvageController`, `HotbarController` (saved as `v746`).
- **Verification:** `loadstring` compile check passed on all 10 scripts (`COMPILE OK`); Play Solo verified `ShelfProp_Item_FieldBackpack` stocked on `ItemsGearRackBay`, `GetPouchCapacity` (`2` unarmed → `1` with `Glock` → `8` with `HasFieldBackpack`), live `StatusWeight` (`15` → `31` with Pack `+6` & Slot 3 `Crowbar +10`), `screen_capture` visual QA, and **0 game console errors** in `get_console_output` before saving (`v746`).


## 2026-12-02 — Riplatki (via Antigravity) — 3-Tier Survival Bag Progression (`Cinch Bundle` → `Courier Pouch` → `Expedition Pack`) (`v747`)
- **Summary of Changes (`"The game part"`, `v747`):**
  - **3 High-Craft 3D Bag Models (`ReplicatedStorage.Assets.ChuteShop.ItemTemplates`):**
    - `Item_CinchBundle` (16 parts): Minecraft-style bulging leather sack with pinched neck, braided hemp drawstring ring, flared ruffled top collar folds, dangling knot tails, brass toggle bead & belt clip (worn on hip).
    - `Item_CourierPouch` (22 parts): Rounded waxed-canvas & saddle-leather cross-body satchel with curved storm flap, twin brass clasps, front zip pocket & side-clipped glowing specimen vial (worn on low hip/back).
    - `Item_FieldBackpack` (30 parts): External aluminum-frame expedition rucksack with padded shoulder harness, sternum strap, storm hood, leather compression straps, lashed tarp bedroll & caged bio-specimen canister (worn on back).
  - **Tiered `BackpackTier` (`0 → 1 → 2 → 3`) Scaling (mirrors `FlashlightTier`):**
    - `Tier 0` (No Bag): `1–2` Specimens, `2` Weapons, `1` Jerrycan, `3` Pepper Spray (`+0` wt).
    - `Tier 1` (`Item_CinchBundle`, `$55`, Shift 1): `4` Specimens, `2` Weapons, `2` Jerrycans, `4` Pepper Spray (`+2` wt).
    - `Tier 2` (`Item_CourierPouch`, `$115`, Shift 2): `6` Specimens, `3` Weapons (`WeaponSlot3`), `2` Jerrycans, `5` Pepper Spray (`+4` wt).
    - `Tier 3` (`Item_FieldBackpack`, `$195`, Shift 3): `8` Specimens, `3` Weapons (`WeaponSlot3`), `3` Jerrycans, `6` Pepper Spray (`+6` wt).
    - `ChuteShopService` guarantees the current shift's highest unlocked bag tier is stocked in `ItemsGearRackBay` (`pool[1]`).
- **Studio Paths Created/Modified:** `ReplicatedStorage.Assets.ChuteShop.ItemTemplates.Item_CinchBundle`, `Item_CourierPouch`, `Item_FieldBackpack`, `BioSalvageDefs`, `ChuteShopDefs`, `StatusEffectDefs`, `ChuteShopService`, `BioSalvageService`, `CombatService`, `SalvageService`, `StatusEffectService`, `HotbarController` (saved as `v747`).
- **Verification:** `loadstring` compile check passed on all 9 scripts (`COMPILE OK`); Play Solo verified `ShelfBundle=true`, `Tmpls=(16,22,30)`, `Cap=(2,1,4,6,8)`, `Wt=(15,17,19,21)` across `BackpackTier = 0..3`, and **0 game console errors** in `get_console_output` before saving (`v747`).


## 2026-12-02 — Riplatki (via Antigravity) — Selectable Hotbar Bag Slot (`[4]`), Expandable Bag Tray & `[J]/[K]/[L]` Keybinds (`v749`)
- **Summary of Changes (`"The game part"`, `v749`):**
  - **Selectable Bag Slot & Expandable Bag Tray (`StarterGui.PixelGame_Hotbar`, `HotbarController`):**
    - Added `Slot_4` (`BUNDLE` / `POUCH` / `BACKPACK`) to `HotbarRoot.Slots` (hidden when `BackpackTier == 0` so the hotbar stays compact `336×58`; widens cleanly to `442×58` when `BackpackTier >= 1`). Clicking `Slot_4` or pressing **`[4]`** on foot toggles `BagTray` directly above the hotbar (`BagTrayOpen` attribute).
    - `BagTray` dynamically scales to the player's bag tier (`1` slot `[J]` at Tier 1, `2` slots `[J][K]` at Tier 2, `3` slots `[J][K][L]` at Tier 3) and displays stored `WeaponSlot3`, spare `Jerrycan` fuel charges, `PepperSpray`, `BioPouch` specimens, or vacant `EMPTY [J/K/L]` slots.
    - Pressing **`[J]`**, **`[K]`**, **`[L]`** (on foot, alive, not seated so `VanController`'s seated `K`/`L` cab/headlight keys stay intact) or clicking any bag slot card selects/uses that item.
  - **Dynamic HUD Clearance (`HealthBarController`):**
    - `HealthBarController` reads `BagTrayOpen` and smoothly lifts `PixelGame_Health.HealthRoot` above `BagTray` while open (`8px+` clearance, `56.5px` gap observed at Studio viewport), returning to `Y = 0.822` when closed.
- **Studio Paths Modified:** `StarterGui.PixelGame_Hotbar` (`Slot_4`, `BagTray`), `StarterPlayer.StarterPlayerScripts.Client.Controllers.HotbarController`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.HealthBarController` (saved as `v749`).
- **Verification:** `loadstring` compile check passed on `HotbarController` and `HealthBarController` (`COMPILE OK`); Play Solo verified `BackpackTier` `0 → 1 → 3` (`336×58` → `442×58`, `BagTray` `118×54` → `322×54` showing `[J] GLOCK 9MM`, `[K] SPARE FUEL`, `[L] PEPPER SPRAY`), `screen_capture` visual QA (`healthBottom=331.0 < trayTop=387.5 < trayBottom=441.5 < rootTop=444.5`), and **0 game console errors** in `get_console_output` before saving (`v749`).


## 2026-12-02 — Miah (via Antigravity) — Synced Graveyard Express Team Rules & Safe Git Staging
- **Summary of Changes:** Updated `GEMINI.md`, `CLAUDE.md`, and `README.md` with project place IDs, team guardrails, and selective git-staging guidance.
- **Studio Paths Modified/Created:** None; workflow docs only.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-02 — Riplatki (via Antigravity) — 4-Tier Flashlight Levels, Battery Health & Tiered Flickering (`v750`)
- **Summary of Changes:** Added four flashlight tiers, server-authoritative battery drain/recharge and upgrades, tiered optics/flicker, and Hotbar battery status. Verified tier progression, battery drain, HUD, and zero console errors.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Shared.FlashlightDefs`, `ReplicatedStorage.Shared.ChuteShopDefs`, `ServerScriptService.Server.Services.{FlashlightService, ChuteShopService}`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{FlashlightController, HotbarController}`.
- **New Dependencies:** Flashlight battery and charging attributes.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — Level 0 Spawn Fix, Flashlight Models & Tier-Swapping Tools (`v752`)
- **Summary of Changes:** Removed the tier-2 spawn bump, created four Blender flashlight models, and added automatic tier-based tool swapping. Verified Level 0 spawn and upgrades through Level 3 with zero console errors.
- **Studio Paths Modified/Created:** Flashlight models, `FlashlightDefs`, `FlashlightService`, and `ProgenitorMonster`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — High-Craft PBR Flashlights & FBX Auto-Loader (`v754`)
- **Summary of Changes:** Rebuilt all four flashlights with PBR maps and updated `FlashlightService` to load Blender FBX names, align/scale imports, and weld child meshes. Verified compilation and Level 0 spawn with zero console errors.
- **Studio Paths Modified/Created:** `Assets/Flashlights/`, `FlashlightService`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — Imported PBR Flashlight Meshes Wired into Tools and ChuteShop (`v755`)
- **Summary of Changes:** Wired imported PBR MeshParts into flashlight tools and ChuteShop templates, aligned and scaled them, and removed raw imports from Workspace. Verified tier swaps retain PBR textures and zero console errors.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.Tools.FlashlightModels`, `ReplicatedStorage.Assets.ChuteShop.ItemTemplates`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — Proportional Optics Boost Across Flashlight Levels (`v757`)
- **Summary of Changes:** Increased flashlight brightness, spill, bounce, and tiered reach while retaining engine-valid SpotLight ranges; softened Level 0 flicker. Verified dark-highway visibility at Levels 0 and 3 and zero console errors.
- **Studio Paths Modified/Created:** `FlashlightDefs`, `FlashlightController`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — Over-the-Shoulder Flashlight Animation & Grip (`v758`)
- **Summary of Changes:** Added a raised survivor flashlight pose and calibrated tool grip for a forward-facing hold. Verified framing and zero console errors.
- **Studio Paths Modified/Created:** `FlashlightController`, `FlashlightService`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — HUD View-Bobbing, Turn Inertia & Depth Parallax (`v760`)
- **Summary of Changes:** Added `HUDInertiaController` for gameplay HUD movement, camera-turn inertia, depth parallax, locomotion bobbing, and van rumble while excluding protected and interactive UI. Verified settling without drift and zero console errors.
- **Studio Paths Modified/Created:** New `HUDInertiaController`, `ControllerList`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — Purchase-Gated Shoulder Clip & Tactical Harness (`v761`)
- **Summary of Changes:** Gated the `[T]` shoulder clip behind purchase and added a fitted R6 harness with the mounted PBR flashlight. Verified the purchase gate, harness, and zero console errors.
- **Studio Paths Modified/Created:** `FlashlightService`, `FlashlightController`, `ChuteShopService`.
- **New Dependencies:** `UnlockedShoulderClip` attribute.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — Top-of-Shoulder Clamp Mount & ChuteShop Display (`v763`)
- **Summary of Changes:** Moved the flashlight clamp and beam origin to the right shoulder and upgraded the ChuteShop shoulder-clip display model. Verified visual fit and zero console errors.
- **Studio Paths Modified/Created:** Flashlight harness/controller and `Item_BatteryCrate` template.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — Scavengeable AA Batteries & No Auto-Recharge (`v764`)
- **Summary of Changes:** Removed passive flashlight recharge and added world/chest AA battery pickups, spare-battery capacity, `[R]` reload, and Hotbar/bag integration. Verified pickup/reload behavior and zero console errors.
- **Studio Paths Modified/Created:** `ChunkBuilder`, `SalvageService`, `SalvageChestController`, `FlashlightController`, `HotbarController`.
- **New Dependencies:** `BatteryId` anti-dupe identifiers and flashlight spare-battery attributes.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — Wearable Bags & Replicated Reach-and-Pull Animation (`v765`)
- **Summary of Changes:** Added tiered wearable bags and replicated reach-and-pull animations for bag items. Verified all three bag tiers, props, cleanup, and zero console errors.
- **Studio Paths Modified/Created:** `ChuteShopService`, new `BagAnimController`, `ControllerList`.
- **New Dependencies:** Bag pull and tray replication attributes.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — Hotbar ↔ Bag Drag-and-Drop & Equip-to-Stow (`v770`)
- **Summary of Changes:** Added server-authoritative bag slots, drag-and-drop, slot swapping, and keybind-based stow/pull behavior with animations. Verified storage operations, HUD, and zero console errors.
- **Studio Paths Modified/Created:** `ChuteShopService`, `CombatService`, `HotbarController`, `BagAnimController`.
- **New Dependencies:** `BagSlot1..3` attributes and `ChuteShopAction` bag actions.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — Riplatki (via Antigravity) — Optimized Oil Trail & Lighter Fire System (`v772`)
- **Summary of Changes:** Added oil/lighter tools and a spatially hashed, pooled fire system with frontier-driven spread and integrations for combat, monsters, Hotbar, and bag storage. Verified fire spread and zero console errors.
- **Studio Paths Modified/Created:** OilFire tools, `OilFireService`, `OilFireController`, related service/controller registrations and integrations.
- **New Dependencies:** `OilFireService` registration.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — justhyne1205 (via Antigravity) — Forced First Person in Main Game (`v775`)
- **Summary of Changes:** Locked the main game to first person while preserving the van chase camera; audited modal cursor behavior, added `[Y]`/`[U]` shortcuts, and adjusted carried-item framing. Lobby remains third person. Verified transitions and zero console errors.
- **Studio Paths Modified/Created:** `StarterPlayer`, relevant `StarterGui` screens, client controllers, `PackageService`, `ChuteShopService`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — justhyne1205 (via Antigravity) — Haunted Manors, Cursed Contraband, Extended Shifts & Corporate Audit (`v783`)
- **Summary of Changes:** Added walk-in two-story manors, indoor drops and contraband, curse surges, scaling shift timers/quotas, and a corporate audit countdown. Integrated selling, carrying, physics, and monster behavior. Verified manor interiors, curse sequence, audit cancellation, and zero script errors.
- **Studio Paths Modified/Created:** Manor assets; contraband definitions/services/controllers; map, shift, monster, salvage, status, shop, tether, package, and related client systems.
- **New Dependencies:** Contraband remotes/attributes and manor/drop data.
- **Next Steps / Known Issues:** None.

## 2026-12-03 — justhyne1205 (via Antigravity) — PBR Haunted Manor Overhaul & Indoor Ambience (`v788`)
- **Summary of Changes:** Rebuilt both manors with Blender PBR assets, increased indoor supplies, added ambient light flicker and stream-in door sync, and isolated outdoor audio inside manors. Verified both interiors and zero script errors.
- **Studio Paths Modified/Created:** Manor assets, `ContrabandDefs`, `ChunkBuilder`, `ContrabandService`, `ContrabandController`, `AudioController`, `RainController`.
- **New Dependencies:** `InManorZone` attribute and manor ambience audio.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — justhyne1205 (via Antigravity) — FP Shadow, Cursor, Manor Sealing & Indoor Audio Fixes (`v790`)
- **Summary of Changes:** Fixed first-person shadows and cursor unlock, restricted TTS to Pip warnings, spaced manors, fixed Crawlie collision/finisher behavior, sealed empty manors after curse surges, and muted outdoor ambience indoors. Verified behavior and zero script errors.
- **Studio Paths Modified/Created:** Manor assets, procedural road and Crawlie modules, shift/contraband services, and related client controllers.
- **New Dependencies:** `InManorZone` and manor sealing attributes.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — Antigravity — Non-Destructive Reversible HUD Overhaul (`v794`)
- **Summary of Changes:** Added a centrally controlled, reversible HUD polish layer with safe-zone layout, CRT hardware styling, health/hotbar treatments, atmosphere effects, and contextual keybind dock. Verified live revert/reapply and zero script errors.
- **Studio Paths Modified/Created:** New `HUDThemeConfig` and `HUDPolishController`; `ControllerList`, `HUDInertiaController`.
- **New Dependencies:** `HUDThemeConfig` feature flags and local opt-out attribute.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — justhyne1205 (via Antigravity) — Manor Entry Marker, Pip-Only TTS, Surge Alarm & Forest Optimization (`v794`)
- **Summary of Changes:** Hid the manor entry marker, restricted TTS to Pip, added curse-surge alarms, and optimized distant forest generation/streaming while preserving roadside Ultra trees. Verified audio, forest counts, and zero script errors.
- **Studio Paths Modified/Created:** Shift/map services, `ChunkBuilder`, and shift/contraband/audio controllers.
- **New Dependencies:** Manor surge proximity/urgency attributes.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — justhyne1205 (via Antigravity) — Bridge Hole Fix, Cleanup & Forest Density (`v795`)
- **Summary of Changes:** Sealed bridge approach gaps, archived stray legacy map objects, and adjusted forest density. Verified cleanup, bridge banks, visuals, and zero script errors.
- **Studio Paths Modified/Created:** `ChunkBuilder`, `MapService`, `RuntimeStudioCleanup`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — Antigravity — Custom Analog-CRT Crew Roster (`v795`)
- **Summary of Changes:** Replaced the default player list with a reversible CRT crew roster showing player status, health, and stats, with collapse/expand and notification positioning. Verified revert/reapply and zero script errors.
- **Studio Paths Modified/Created:** New `LeaderboardController`; `HUDThemeConfig`, `ControllerList`, `HUDInertiaController`.
- **New Dependencies:** `CustomLeaderboard` feature flag.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — Antigravity — Dispatch Ignition, Crew Synergy & CRT Phase Stamps (`v797`)
- **Summary of Changes:** Added independently reversible HUD features for the dispatch button, crew status signals, and cinematic phase/location stamps. Verified visuals, revert/reapply, and zero script errors.
- **Studio Paths Modified/Created:** `HUDThemeConfig`, `HUDPolishController`, `LeaderboardController`.
- **New Dependencies:** Three HUD feature flags.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — Antigravity — Persistent Wrist PDA & Custom CRT Cursor (`v798`)
- **Summary of Changes:** Kept the Wrist PDA hint visible after first use and added a reversible custom pointer/first-person reticle with ESC-menu handling. Verified behavior and zero script errors.
- **Studio Paths Modified/Created:** `ShiftController`, new `CustomCursorController`, `HUDThemeConfig`, `ControllerList`.
- **New Dependencies:** `CustomCursor` feature flag and local opt-out attribute.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — justhyne1205 (via Antigravity) — Manor Colliders, Forest Border, Flip Van & Surge Alarms (`v799`)
- **Summary of Changes:** Added manor exterior colliders, sealed forest-border gaps, improved safe van flipping and garage layout, and increased curse-surge alarm volume. Verified geometry, flip behavior, and zero script errors.
- **Studio Paths Modified/Created:** Manor assets, `Hand_Truck_01`, `ChunkBuilder`, `MapService`, `ShiftService`, and related controllers.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — Antigravity — Custom Cursor LockFirstPerson Modal Unlock Fix (`v800`)
- **Summary of Changes:** Fixed cursor mode detection across `[N]`, Wrist PDA, and visible modal buttons, improved hover/click handling, and verified unlock/relock and zero new script errors.
- **Studio Paths Modified/Created:** `CustomCursorController`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — Antigravity — Hybrid Procedural + Keyframe R6 Locomotion (`v801`)
- **Summary of Changes:** Added reversible procedural lower-body locomotion, reverse walk/run playback, foot placement, and first-person framing adjustments. Verified movement and zero new script errors.
- **Studio Paths Modified/Created:** `Animate`, new `ProceduralLocomotionController`, `SprintController`, `ControllerList`.
- **New Dependencies:** `ProceduralLocomotionEnabled` attribute.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — Antigravity — Refined Directional R6 Leg Rotation & Deadzoned Curb Stepping (`v802`)
- **Summary of Changes:** Removed exaggerated torso overlays and refined subtle hip-pivoted directional leg rotation with a flat-ground deadzone. Verified movement and zero new script errors.
- **Studio Paths Modified/Created:** `ProceduralLocomotionController`, `SprintController`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — justhyne1205 (via Antigravity) — Gentle Forest Tree Count & Ring 2 Trim (`v803`)
- **Summary of Changes:** Reduced tree counts and mid-fog tree complexity to improve performance while preserving roadside Ultra fidelity. Verified highway benchmark and zero script errors.
- **Studio Paths Modified/Created:** `ChunkBuilder`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-04 — justhyne1205 (via Antigravity) — Fine-Tuned Forest Tree Density (`v804`)
- **Summary of Changes:** Made a small density increase between the prior forest configurations while retaining lightweight Ring 2/3 treatment. Verified highway counts and zero script errors.
- **Studio Paths Modified/Created:** `ChunkBuilder`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-05 — Antigravity — Eliminated Walk Torso Sway & Stabilized Strafe Rotation (`v805`)
- **Summary of Changes:** Removed side-to-side torso sway from the locomotion animation and applied smooth strafe-only yaw. Verified movement, curb stepping, undo/restore, and zero new script errors.
- **Studio Paths Modified/Created:** `ProceduralLocomotionController`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-05 — Antigravity — Per-Player Run Card Upgrades, 4 Difficulties, Fear Escalation & Non-P2W Cosmetics (Main `v811`)
- **Summary of Changes:**
  - **Per-Player Run Card Upgrades:** Built Blender 3.6 `UpgradeDropCage` (`Assets/Cards/UpgradeDropCage.fbx`, `.blend`, `_Albedo.png`), Studio `UpgradeCageTemplate`, `CardUpgradeDefs` (18 **Run-only** cards across `Common`/`Uncommon`/`Rare`/`Epic`/`Curse` rarities, 6 tags & 2/3-piece synergies, `LV 1–3`, and strict `StatCaps`), `CardUpgradeService` (independent per-player 3-card drafts with `2` rerolls + Synergy reroll), `StarterGui.PixelGame_CardDraft` 16-bit CRT modal (`AssetCatalog.Images`), `CardUpgradeController` (cage `SurfaceGui`s, drop-chain sway, massless welded `DeliveryVan.UpgradeCardRack`), Cmdr `dropcards`, and hooks into `ShiftService`, `StatusEffectService`, `CombatService`, `OilFireService`, `SprintService`, `FlashlightService`, `BioSalvageService`, and `VanUpgrades`.
  - **4 Difficulty Modes (`CASUAL`, `STANDARD`, `HARDCORE`, `NIGHTMARE`):** Added `DifficultyDefs` across Lobby & Main Game; wired into Lobby bay cycling (`HubLobbyService`, `HubLobbyController`, `LobbyAtmosphereController`, cleaned residual `[HARDCORE SOON]` label on `BayHUD.BayPanel.HostControlsRow.DiffBtn.Label`), Main Game `DataService`, `ShiftService`, `ShiftController`, `VanDamageService`, `MonsterService`, `WristService`/`WristMenuController`, and Cmdr `setdifficulty`.
  - **Fear Meter Escalation:** Added difficulty- & card-scaled `BioSalvageService:AddFear` / `GetCrewFearMetrics`, gunshot fear spikes (`CombatService`, `VanBuildService`), `HUDPolishController` `Fear` attribute fix, `BioSalvageController` threshold readouts, and `MonsterService` 3-tier `CrewFearTier` attraction & apex monster nudges (`Karnabo`, `Wulver`, `PhantomSemi`, `ChaseMonster`, `SpireStalker`, `Progenitor`).
  - **Non-P2W Cosmetics:** Expanded `CosmeticDefs` in both places with `ForestCamo`, `BoneChalk`, `BrassIndustrial`, badge-locked `SkinwalkerTrophy` (`ChaserSurvivor`), and 6 purely cosmetic `FlashlightSkin`s (`StandardIssue`..`ObsidianChrome`), Lobby `Garage` `LIGHTS` tab (`Tab_Lights`), `LobbyPlayerController` props, and Main Game `FlashlightController` / Wrist PDA equip UI. *(Skinwalker boss fight intentionally omitted per user direction.)*
  - Verified Main Game in Play Solo (`0` project console errors; captured `PixelGame_CardDraft` UI & physical hanging `CardUpgradeCages`) and saved to TeamCreate `v811`.
- **Studio Paths Modified/Created:**
  - *Main Game (`The game part`, `93445054108906`):* `ReplicatedStorage.Shared.{DifficultyDefs, CosmeticDefs, CardUpgradeDefs, NetDefs, VanUpgrades}`, `ReplicatedStorage.Assets.CardDraft.UpgradeCageTemplate`, `StarterGui.PixelGame_CardDraft`, `ServerScriptService.Server.Core.ServiceList`, `ServerScriptService.Server.Services.{DataService, ShiftService, CardUpgradeService, MonsterService, VanDamageService, WristService, BioSalvageService, CombatService, VanBuildService, OilFireService, SprintService, FlashlightService, StatusEffectService}`, `ServerScriptService.Cmdr.Commands.{setdifficulty*, dropcards*}`, `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{ShiftController, WristMenuController, HUDPolishController, BioSalvageController, FlashlightController, CardUpgradeController}`.
  - *Lobby (`Graveyard Express`, `124598324996118`):* `ReplicatedStorage.Shared.{DifficultyDefs, CosmeticDefs}`, `StarterGui.Garage.ModalRoot.FilterBar.Tab_Lights`, `StarterGui.BayHUD.BayPanel.HostControlsRow.DiffBtn.Label`, `ServerScriptService.Server.Services.{DataService, HubLobbyService}`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{HubLobbyController, LobbyAtmosphereController, LobbyPlayerController}`.
- **New Dependencies:** Remotes `CardDraftAction`, `CardDraftState`, `CardDraftFX`; attributes `RunDifficulty`, `CrewFearTier`, `EquippedFlashlightSkin`, `CardVanSpeedBonus`, `CardBoostRegenBonus`, `CardVanDamageReduction`; Cmdr `dropcards`, `setdifficulty`.
- **Next Steps / Known Issues:** Lobby Studio hit an MCP Play Solo latch (`Start play hasn't finished yet` after Server QA passed with `0` console errors) — click **Stop** and **Save (`Cmd+S`)** in the Lobby (`Graveyard Express`) Studio window and commit open script Drafts in both places.

## 2026-12-06 — Antigravity — P.A.R.A.L.L.A.X. Universe Bible (Vault Docs)
- **Summary of Changes:** Added `Vault/03 - Content Bibles/P.A.R.A.L.L.A.X. Universe Bible.md` establishing the shared P.A.R.A.L.L.A.X. megacorporation canon connecting *Graveyard Express*, *Elevator to Floor 0*, *SUBMERGED*, and *Gravity Reload* (3-tier acronym truth, public facade vs. ruthless experimentation reality, corporate divisions, optional Floor 0 rift thread, and cross-game Easter egg / badge hooks). Cross-linked from `Vault/00 - Dashboard.md` and `Vault/03 - Content Bibles/Mascots & Corporate Lore.md`.
- **Studio Paths Modified/Created:** None (Vault documentation only).
- **New Dependencies:** None.
- **Next Steps / Known Issues:** Optional future pass to plant matching shipping-manifest / `SA-98` / cross-game `BadgeService` Easter eggs across each Roblox place.

## 2026-12-23 — Antigravity — Towering Skinned Forest Lurker (`Monster7_ForestHunter`), Tree-Hiding & Procedural Tree-Pushing
- **Summary of Changes:**
  - **3D Model & Rigging:** Generated the redesigned towering, sapling-thin, stump-footed Forest Lurker from approved concept `v3` via Meshy (`image_to_3d` `01a2a337-8bb0-7401-b937-b6bce0071bb8`, `check_rigging` `01a2a338-5b0e-7698-bd5a-7bbb5f06d1cb`, `rig_model` `01a2a338-99fd-77ce-957c-525587bd7b10`, 50 Mixamo bones + finger joints), cleaned and texture-packed in Blender (`Assets/Monsters/Monster7_ForestHunter_New.fbx`, 15,840 tris, 1.22 MB), uploaded to Roblox (`assetId: 128708466681143`), scaled to `38.0` studs with `RootPart` + `Motor6D` (`RootJoint`) + `EyeL`/`EyeR`/`MouthGlow`, placed directly behind the old `Workspace.MonsterModels.Monster7_ForestHunter`, and updated `ReplicatedStorage.Assets.Monsters.Monster7_ForestHunter` (keeping `Monster7_ForestHunter_Legacy`).
  - **Tree-Hiding & Procedural Tree-Pushing (`ForestHunter`, `ForestHunterController`, `WristMenuController`):** Server `ForestHunter` now snaps `Stalk`/`Creep` spawns behind nearby forest trees (`ForestHunterHiding`, `ForestHunterTreePos`, `ForestHunterHideSide`). Client `ForestHunterController` drives the 50-bone GPU skinned rig with analytical 2-bone arm IK: crouching/wrapping claws around tree trunks and peeking out while unobserved, and procedurally grabbing & bending nearby trees laterally (`28°–34°`) with spatial wood-creak SFX during `Charge` / post-`Screech` bursts before smoothly springing them back.
  - Verified in Play Solo (`Cmdr` `forestmonster spawn/charge/attack/clear`: `39.0` studs tall, `50` bones, `0` game script errors), visually verified behind old `Monster7_ForestHunter` in Edit `screen_capture`, and saved in Studio.
- **Studio Paths Modified/Created:** `Workspace.MonsterModels.Monster7_ForestHunter_New`, `ReplicatedStorage.Assets.Monsters.{Monster7_ForestHunter, Monster7_ForestHunter_Legacy}`, `ServerStorage.Modules.Monsters.ForestHunter`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{ForestHunterController, WristMenuController}`.
- **New Dependencies:** Replicated player attributes `ForestHunterHiding`, `ForestHunterTreePos`, `ForestHunterHideSide`.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Fix `MonsterService:357` Active-Shift Crash & ForestHunter Ground Snapping
- **Summary of Changes:**
  - **`MonsterService`:** Hoisted `local function getBioSalvage()` above `MonsterService:Start()` so `Scheduler` no longer throws `attempt to call a nil value` at line `357` during `Active` shifts (which had halted all `m:Update()` ticks, preventing natural `ForestHunter` spawns and freezing admin-spawned encounters in place).
  - **`ForestHunter`:** Updated `trySnapToGroundY` to raycast past forest tree canopies (`isForestTreePart`) and high overhangs (`> fallbackY + 12`) so the monster snaps cleanly onto the ground instead of canopies/roofs.
  - **`ForestHunterController`:** Updated `checkPlayerSpotted` to check unobstructed gaze against both `Head` and `Spine2`/`Spine1` when not hiding behind a tree (requiring `Head` gaze when hiding).
  - Verified in Play Solo (`ShiftPhase = Active`, `forestmonster charge` closing `47.1 -> 8.6` studs at `posY = 1.91`, transitioning to `Attack` and dealing `123 -> 93` HP, `0` game script errors) and saved to Roblox.
- **Studio Paths Modified/Created:** `ServerScriptService.Server.Services.MonsterService`, `ServerStorage.Modules.Monsters.ForestHunter`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.ForestHunterController`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — 4 Segmented `EditableMesh` Tall Horror Trees, `TreeFlexController` & Forest Lurker Animation/IK Overhaul
- **Summary of Changes:**
  - **4 Tall Segmented Horror Trees (`Assets/Props/ForestTrees_V2/` -> `ReplicatedStorage.Assets.MapModels.HorrorKit_Props`):** Built 4 single-mesh segmented trees in Blender (`TallTree_01_ShadowPine` `42` studs / `102338141381690`, `TallTree_02_GnarledCanopy` `40` studs / `130127727879309`, `TallTree_03_DeadwoodSpire` `44` studs / `93866887544689`, `TallTree_04_BentHemlock` `39` studs / `130021098821134`) with 12 vertical trunk segments and radial foliage/boughs for `EditableMesh` deformation. Integrated into `ChunkBuilder` (60% spawn mix, tagged `"FlexEditableTree"`) and `ForestHunter` cover detection.
  - **`TreeFlexController` (`StarterPlayerScripts.Client.Controllers.TreeFlexController`, `ControllerList`):** Promotes up to `16` nearby `"FlexEditableTree"` meshes within `260` studs into live `EditableMesh` instances (`AssetService:CreateEditableMeshAsync`), waving outer branches and leaves independently in ambient/storm wind and curving trunks segment-by-segment with spring-damper crown whip when pushed by `ForestHunterController`.
  - **`ForestHunterController` Animation & Blended IK Overhaul:** Fixed world-space spine pitch (`-24°` true forward hunch), added hip/torso counter-rotation, twist-stabilized limbs (`aimBoneWithPole`), 30-bone finger curling (`setHandCurl`), natural wide flank arm swings (no stiff zombie arms), and a smooth per-arm `Free -> Reach -> Grip -> Release` IK state machine that reaches to the tree surface and stays glued to the bending `EditableMesh` trunk.
  - Verified in Play Solo (`ShiftPhase = Active`, `TaggedFlexTrees = 182`, `CreateEditableMeshAsync = true`, `forestmonster charge` `42.2 -> 9.4` studs, `Attack` dealing `123 -> 92` HP, `0` game script errors) and saved to Roblox.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.MapModels.HorrorKit_Props.TallTree_01..04`, `ServerStorage.Modules.ChunkBuilder`, `ServerStorage.Modules.Monsters.ForestHunter`, `StarterPlayer.StarterPlayerScripts.Client.Core.ControllerList`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{TreeFlexController, ForestHunterController}`.
- **New Dependencies:** CollectionService tag `FlexEditableTree`.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Realistic PBR Overhaul for the 4 `EditableMesh` Tall Horror Trees
- **Summary of Changes:**
  - **Realistic 1024×1024 PBR Atlas & Sculpted Geometry (`Assets/Props/ForestTrees_V2/`):** Replaced the low-poly tree meshes with realistic sculpted single-mesh models featuring ground-hugging 3D roots, 16-ring furrowed trunks, 3-level visible woody branches & fine twigs, seamless noise-warped moss-to-bark blending up into bark crevices, and curved alpha-cutout pine needle / serrated oak leaf sprays (`trees_pbr_albedo_alpha.png`, `trees_pbr_normal.png`, `trees_pbr_roughness.png`).
  - **Uploaded & Replaced Templates (`ReplicatedStorage.Assets.MapModels.HorrorKit_Props`):** `TallTree_01_ShadowPine` (`43` studs, `72115891102180`), `TallTree_02_GnarledCanopy` (`41` studs, `116550459278455`), `TallTree_03_DeadwoodSpire` (`45` studs, `91645414393062`), and `TallTree_04_BentHemlock` (`40` studs, `78089574876492`) with 3-map `SurfaceAppearance` (`AlphaMode = Transparency`).
  - **`TreeFlexController`:** Tuned `MAX_ACTIVE = 12` with 3-frame round-robin ambient wind stagger (keeping pushed trees at 60 FPS), locked roots below `normH = 0.22`, and preserved `SurfaceAppearance.AlphaMode = Transparency` on promoted `EditableMesh` clones.
  - Visually verified in Edit `screen_capture` alongside `Monster7_ForestHunter_New`, verified in Play Solo (`ShiftPhase = Active`, `Tagged = 188`, `ActiveFlex = 36`, `AlphaMode = Transparency`, `forestmonster charge` `48.3 -> 9.1` studs, `Attack` dealing `123 -> 92` HP, `0` game script errors), and saved to Roblox.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.MapModels.HorrorKit_Props.TallTree_01..04`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.TreeFlexController`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Fix Forest Lurker Backwards-Twisted Hands & Add True Towering Giant Stride (`ForestHunterController`)
- **Summary of Changes:**
  - **Fixed Arm/Hand Twist (`ForestHunterController`):** Fixed the `aimBoneWithPole` up-vector sign flip in both free-arm locomotion (`+fwd` inward instead of `-fwd`) and `solve2BoneArmIK` (`-poleOrtho` for inner-elbow/palm crease) so elbows bend forward, thumbs point forward, and palms face inward.
  - **Towering Giant Locomotion ("Slow-Looking but Fast"):** Replaced the fast `6.4 rad/s` time loop with a distance-driven **24-stud giant stride** (`stridePhase += (horizDelta / 24.0) * pi`, ~`0.54` cycles/sec at `26` studs/s = 1 massive footstep every ~`0.92s`), asymmetric `computeGiantLeg` gait (`-34°` push-off to `+44°` reach with `60°` swing knee bend and straight stance), inverted-pendulum hip vault + heavy foot-plant drop (`±1.65` stud lateral weight shift, `±15°` hip yaw, `±6.5°` pelvic roll), counter-rotating `-22°` forward-hunched torso, delayed heavy pendulum arms (`-42°` to `+34°`), and bass ground-stomp SFX + subtle proximity camera tremor.
  - Visually verified mid-stride pose in Edit `screen_capture` (front-3/4 and side profile) and restored showcase rest pose; verified in Play Solo (`ShiftPhase = Active`, `46.2 -> 8.2` studs, `Attack` dealing `123 -> 93` HP, `0` game script errors); saved to Roblox.
- **Studio Paths Modified/Created:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.ForestHunterController`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Colossal Skinwalker 3D Remake (`Monster6_Skinwalker`) (`v828`)
- **Summary of Changes:**
  - **3D Model, Blender Sculpt & Custom 17-Bone Skinned Crawler Rig:** Generated the redesigned Colossal Skinwalker via Meshy (`image_to_3d` `01a2a428-ce3d-740f-8346-549ce6c45206`, `30` credits) from approved concept `skinwalker_v3_full_b_1798049931786.jpg`; sculpted smaller/fractured hind legs with bone fracture shards, ragged side-mounted skull eye sockets with bloodshot Makima-ring eyes, disheveled draping hair, dark-brown fur pelt, spindly clawed pale forearms, and raw crimson fleshy underside with curved flank ribs that do not touch at the center in Blender (`Assets/Monsters/Monster6_Skinwalker_New.fbx`, `16,200` tris, 1024×1024 PBR), rigged with custom 17-bone `SkinwalkerArmature` (`Torso`, `Head`, `Jaw`, `UpperArmL/R`, `ForearmL/R`, `HandL/R`, `FingersL/R`, `UpperLegL/R`, `LowerLegL/R`, `FootL/R`), and uploaded to Roblox (`assetId: 108372805714509`).
  - **Studio Placement & Template Wiring:** Placed `Workspace.MonsterModels.Monster6_Skinwalker_New` flush on the baseplate (`Y ≈ 0.15`, right-handed identity rotation, `HipHeight = 8.2`, `RootPart` + `Motor6D` `RootJoint`) in `Workspace.MonsterModels`, backed up the old template as `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker_Legacy`, and replaced `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker`.
  - **Skinned Procedural IK & Ragdoll Driver (`ChaseMonsterController`, `WristMenuController`):** Upgraded `ChaseMonsterController` (`buildActiveChaser` & `applyColossalWorldBones`) to detect `Bone` rigs, strip `AnimationController`/`Animator`, keep `RootPart` anchored + `Mesh_0` unanchored, cache `restRotOffset` + pure-translation `restRel`, and drive all 17 bones via `Bone.Transform` in parent-before-child `BONE_ORDER` using live limb-length attributes (`UA=25.6`, `FA=29.0`, `UL=18.2`, `LL=17.7`, `Foot=8.8`), preserving all chase IK, van-swallowing, ragdoll broken legs, and finishers. Updated `WristMenuController`'s `keepSkinnedMotors` to include `Monster6_Skinwalker`.
  - Verified flush placement in Edit `screen_capture`, verified live Play Solo (`ShiftPhase = Active`, `chasemonster spawn`: `17` bones, `PrimaryPart.Anchored = true`, `Mesh_0.Anchored = false`, `LegDragVerified = true`, active non-NaN `Bone.Transform` across torso/head/jaw/arms/legs, clean `chasemonster clear`, `0` game script errors), and saved to Roblox (`v828`).
- **Studio Paths Modified/Created:** `Workspace.MonsterModels.Monster6_Skinwalker_New`, `ReplicatedStorage.Assets.Monsters.{Monster6_Skinwalker, Monster6_Skinwalker_Legacy}`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.{ChaseMonsterController, WristMenuController}`.
- **New Dependencies:** Model attributes `SkinnedSkinwalkerRig`, `UpperArmLength`, `ForearmLength`, `UpperLegLength`, `LowerLegLength`, `FootLength`.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Colossal Skinwalker v7 Rebuild (`Monster6_Skinwalker`) (`v829`)
- **Summary of Changes:**
  - **Concept & 3D Model (`Assets/Monsters/Monster6_Skinwalker_V7.fbx` -> `assetId: 101514589729753`):** Iterated through v4–v7 concepts (Meshy `image_to_image` `01a2a474-0879-7352-87ba-33746e3d77d7`, `9` credits; Meshy `image_to_3d` `01a2a47a-7ea1-73e4-8b04-831c26e66fd3`, `30` credits) featuring a massive dark-brown furred upper chest, stick-thin gaunt arms with sharp bone spikes bursting out of towering propped elbows and exposed tendons to the shoulders, full hinged lower jaw, face-draping hair over terrified bloodshot Makima-ring eyes inside ragged side skull sockets, open curved flank ribs over raw crimson underside, and a pinched balding lower waist with protruding spine vertebrae, jutting pelvis, and small shattered hind legs.
  - **Blender Floor-Flattening & 18-Bone `RootBone` Armature (`prep_skinwalker_v7.py`):** Deformed the entire lower half (from behind the upper chest through the waist, pelvis, and broken hind legs) completely flat onto `Z = 0`, decimated to `16,500` tris with packed 1024×1024 PBR textures, rigged with 18 bones (`RootBone` separating the flat dragging lower body from the heaving `Torso`), and uploaded under Group `382676491` (`assetId: 101514589729753`) for both native 60 FPS GPU `Bone` skinning and group-owned `EditableMesh` access.
  - **Studio Placement & Legacy Procedural Dragging IK (`ChaseMonsterController`):** Scaled `Workspace.MonsterModels.Monster6_Skinwalker_New` to `(94.2, 60.9, 102.0)` studs (`UA=24.8`, `FA=56.2`, `TotalArm=81.0`, `UL=12.9`, `LL=11.7`, `Foot=7.6`), replaced `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker` (preserving `Monster6_Skinwalker_Legacy`), and tuned `ChaseMonsterController` with `RootBone` first in `BONE_ORDER`, exact 3D rest-triangle arm `restRotOffset`, high-elbow `bendNormal` for house/tree/pole/road grabbing, `maxReachOpt`, `twistScaleOpt = 0.22` for ragdoll legs, zero root heave (`heaveY = 0`) so the lower half drags flat on the asphalt, and rest-jaw angle compensation.
  - Verified in Play Solo (`ShiftPhase = Active`, `chasemonster spawn`: `18` bones including `RootBone`, `PrimaryPart.Anchored = true`, `Mesh_0.Anchored = false`, `LegDragVerified = true`, `GrabKindL/R = House`, valid non-NaN `Bone.Transform`s, clean `chasemonster clear`, `0` game script errors) and saved to Team Create (`v829`).
- **Studio Paths Modified/Created:** `Workspace.MonsterModels.Monster6_Skinwalker_New`, `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController`.
- **New Dependencies:** `RootBone` in `BONE_ORDER`.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Colossal Skinwalker v8 Geometry & Leg Cleanup (`assetId: 88540979299693`) (`v835`)
- **Summary of Changes:**
  - **Blender Volumetric Cleanup (`prep_skinwalker_v8.py` -> `Assets/Monsters/Monster6_Skinwalker_V8.fbx`, `0` Meshy credits):** Fixed all three v7 mesh defects starting from the raw `skinwalker_v7_meshy.glb`:
    1. Deleted the stray floating 3rd foot and skewed leg stub, centered the pelvis, and symmetrically mirrored the cleanest broken hind leg (with subtle organic asymmetry) so there are **exactly 2 broken hind legs and 2 feet**.
    2. Slimmed down the bloated upper chest belly (`0.62x` Z belly / `0.74x` Z spine) while preserving the shaggy fur pelt, curved flank ribs, deer skull, full hinged lower jaw, hair, and bone-spiked elbows with tendons.
    3. Replaced the `min(z, ...)` clamp with a rigid per-slice vertical drop (`slice_drop`) so the waist, protruding spine, pelvis, and broken hind legs rest flush on the floor with **full 3D volume** (no smudging/pancaking).
  - **Studio Replacement & Play Solo Verification:** Uploaded under Group `382676491` (`assetId: 88540979299693`), placed at `Workspace.MonsterModels.Monster6_Skinwalker_New` (`94.3 × 65.5 × 102.0` studs, `UA=23.1`, `FA=57.2`, `TotalArm=80.3`, `UL=12.4`, `LL=12.2`, `Foot=7.9`), updated `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker` (`Monster6_Skinwalker_Legacy` preserved), visually verified side and top-down views in Edit `screen_capture`s, verified Play Solo (`18` bones including `RootBone`, `LegDragVerified = true`, `GrabKindL/R = House`, clean `chasemonster clear`, `0` game script errors), and saved to Team Create (`v835`).
- **Studio Paths Modified/Created:** `Workspace.MonsterModels.Monster6_Skinwalker_New`, `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Colossal Skinwalker V10 Non-Destructive Back/Pelvis Fix (`assetId: 81671410922988`) (`v835`)
- **Summary of Changes:**
  - **Non-Destructive Blender Fix (`prep_skinwalker_v10.py` -> `Assets/Monsters/Monster6_Skinwalker_V10.fbx`, `0` Meshy credits):** Eliminated the V8 pelvis/back hole and V9 plastic seam by starting fresh from `skinwalker_v7_meshy.glb` and deleting **only** the disconnected floating 3rd foot component (`119` verts), leaving 100% of Meshy's real textured spine, pelvis, and both attached hind legs uncut (`BACK_BOUNDARY_EDGES = 0`, `17,762` tris with zero decimation), smoothly un-yawing the rear half `22°` onto the center axis, gently lowering the pelvis with a Gaussian curve, slimming the chest belly, and rigging 18 bones (`RootBone` + `Torso` + limbs).
  - **Studio Replacement & Verification:** Uploaded under Group `382676491` (`assetId: 81671410922988`), replaced `Workspace.MonsterModels.Monster6_Skinwalker_New` (`86.5 × 56.0 × 102.0` studs, `UA=22.7`, `FA=53.1`, `TotalArm=75.8`, `UL=14.3`, `LL=6.4`, `Foot=6.5`) and `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker` (`Monster6_Skinwalker_Legacy` preserved), visually verified back close-up, side, and top-down views in Studio, verified Play Solo (`18` bones including `RootBone`, `LegDragVerified = true`, `GrabKindL = LampPost`, `GrabKindR = House`, clean `chasemonster clear`, `0` game script errors), and saved (`v835`).
- **Studio Paths Modified/Created:** `Workspace.MonsterModels.Monster6_Skinwalker_New`, `ReplicatedStorage.Assets.Monsters.Monster6_Skinwalker`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Skinwalker Slipping Push-Leg Animation Detail (`ChaseMonsterController`) (`v836`)
- **Summary of Changes:**
  - **Auto-Detected Bigger Leg & 4-Phase Slipping Push-Leg IK (`StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController`):**
    - Measured exact per-leg segment lengths (`legLL1/legLL2` vs `legRL1/legRL2`) in `buildActiveChaser` and automatically selected the longer hind leg (`pushLegSide = "L"` on V10, `24.7` vs `20.7` studs) for `stepSlippingPushLeg`, while the smaller broken hind leg continues dragging limply behind via `stepRagdollLeg`.
    - Implemented a 4-phase frantic traction-slip cycle synced to `crawlTime * 1.15 + 0.18`: **Cock/Hitch Forward** (`0.00..0.30`) -> **Heavy Plant & Strain** (`0.30..0.44` with micro-tremor) -> **Violent Asphalt Slip Backward** (`0.44..0.74` skidding to full rear extension with lateral chatter and an asphalt gravel `spawnDebrisBurst`) -> **Limp Drag Reset** (`0.74..1.00`), driven by analytical 2-bone leg IK aligned with the existing `+Z` bone rest convention.
  - Verified on open highway in Play Solo (`ShiftPhase = Active`, `chasemonster spawn`: `SlipPushLegSide = L`, `Spawning -> Chasing`, `SlipPushCount` incremented `0 -> 1 -> 3`, valid non-NaN leg `Bone.Transform`s, clean `chasemonster clear`, `0` game script errors) and saved to Team Create (`v836`).
- **Studio Paths Modified/Created:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController`.
- **New Dependencies:** Diagnostic attributes `SlipPushLegSide`, `SlipPushCount`.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Skinwalker Road-Edge Grabbing & 6 Chase Intensity Upgrades (`v837`)
- **Summary of Changes:**
  - **1. Road-Edge / Sidewalk Claw-Dragging (`ChaseMonsterController.findEnvironmentAnchor`):** Locked `Chasing` and `HuntingPlayers` (`ChasingPlayer`) arm IK strictly to road curbs, sidewalks, guardrails, and streetlamps (`latProj` `-8..24`, curb fallback `15.5..20.0` studs laterally), while preserving roadside tree grabbing during `Spawning` emergence.
  - **2. Wrecked-Car Throwing (`CarThrow`) & Lane-Slam (`LaneSlam`) Hazards (`ChaseMonster` + `ChaseMonsterController`):** Server schedules `CarThrow` / `LaneSlam` hazards (`ChaseHazardSeq`, `ChaseHazardKind`, `ChaseHazardSide`, `ChaseHazardLane`, `ChaseHazardStart`) with lane-dodge & Boost `[Q]` counterplay (clipping the van jolts velocity and pulls the Skinwalker closer). Client animates snatching/hurling `Prop_CarWreck_Rusted` with tumbling bounce physics, orange sparks, `RoadCrater` scars, and `LaneSlamTelegraph` warnings.
  - **3. Glowing Eyes & Dynamic Rim-Light:** Added `EyeLightAnchor` (`PointLight`) and `EyeGlowL`/`EyeGlowR` tracked to the live `Head` bone, shifting from amber to intense blood-crimson on approach.
  - **4. Close-Range Rear-Window Loom & Claw-Scrape (`< 38` studs):** Lowers and locks the deer skull toward the van's rear glass with widened jaws and periodic orange asphalt claw-scrape sparks.
  - **5. Tighter Pursuit Pressure, Headlight Flicker & Proximity Heartbeat (`ChaseMonster` + `ChaseMonsterController`):** Raised `BaseChaseSpeed = 92` (`MaxBaseChaseSpeed = 96`, `CatchupBonusMax = 18`), added proximity-scaled `DeliveryVan` headlight/cab-dome flicker (cleanly restored in `destroyChaser()`), and added `ChaseHeartbeatSfx` ramping up with closeness.
  - **6. "Forced Against Its Will" Tells & Horn `[H]` Skull-Clutch:** Added periodic distressed skull twitches/whimpers and Horn `[H]` flinch recoil where both arms clutch toward its skull in pain.
  - Verified in Play Solo on the open highway (`ShiftPhase = Active`, `chasemonster spawn` / `spawn 180`: `sawHouseOrTree = false`, `grabKinds = [Road, SwipeMiss]`, `ChaseHazardSeq = 1`, `CarThrow` triggered, `eye = true/true`, `SlipPushCount = 3`, `HeadlightL.SpotLight.Brightness` restored to `3.80`, clean `chasemonster clear`, `0` game script errors) and saved (`v837`).
- **Studio Paths Modified/Created:** `ServerStorage.Modules.Monsters.ChaseMonster`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.ChaseMonsterController`.
- **New Dependencies:** Replicated `DeliveryVan` attributes `ChaseHazardSeq`, `ChaseHazardKind`, `ChaseHazardSide`, `ChaseHazardLane`, `ChaseHazardStart`.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Door-Ripper (`Monster3_DoorRipper`) Skinned Skeletal Upgrade (`assetId: 82305572878613`)
- **Summary of Changes:**
  - **Meshy Multi-Image 3D + Auto-Rigging (Option A, `36` credits approved):** Uploaded 4 multi-angle reference images (front 3/4, high front, left profile, rear 3/4) to Meshy `multi_image_to_3d` (`01a2a4fc-dc0e-71e0-b0ca-72a46451c4fe`, `latest`/`meshy-7.5`, `t-pose`, 2K PBR, 16,000 tris), validated via `check_rigging` (`01a2a4fe-4b46-70c8-93b3-1bb14fa250d4`, `biped`), and rigged via `rig_model` (`01a2a4fe-bbe9-7165-a455-5fc743cd502d`, 52 Mixamo bones including articulated fingers).
  - **Blender Cleanup & Open Cloud Upload:** Scaled to `8.40` studs tall (`8.60 × 8.40 × 1.65` studs), packed `1024×1024` PBR textures (`BaseColor`, `Normal`, `Roughness`, `Metallic`), verified 4 Cycles QA renders, exported `Assets/Monsters/Monster3_DoorRipper_New.fbx`, and uploaded under Group `382676491` (`assetId: 82305572878613`).
  - **Studio Assembly & Skinned IK Controllers:** Assembled `Root` + `RootJoint` `Motor6D` + `Mesh_0` (`DoubleSided = true`, `AnimationController` removed) + sunken pale-white `EyeL`/`EyeR` + `EyeLight`, backed up legacy template to `ReplicatedStorage.Assets.Monsters.Monster3_DoorRipper_Legacy`, replaced `ReplicatedStorage.Assets.Monsters.Monster3_DoorRipper`, and placed `Workspace.MonsterModels.Monster3_DoorRipper_New` behind the legacy model. Upgraded `DoorMonsterController` for full world-space 2-bone Mixamo IK, finger curl (`0.85` door grip, `0.95` ankle grip), spine/head tracking, and pale-white eye glow, and added `"Monster3_DoorRipper"` to `WristMenuController`'s `keepSkinnedMotors`.
  - **Verification:** Visually verified Edit full-body and face close-up `screen_capture`s and tested `Threat`, `Approach`, `CrawlingCab`, `Ripping`, and `Repelled` in Play Solo with **`0` game script errors**.
- **Studio Paths Modified/Created:** `ReplicatedStorage.Assets.Monsters.Monster3_DoorRipper`, `ReplicatedStorage.Assets.Monsters.Monster3_DoorRipper_Legacy`, `Workspace.MonsterModels.Monster3_DoorRipper_New`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.WristMenuController`.
- **New Dependencies:** None (`Assets/Monsters/Monster3_DoorRipper_New.fbx`, Roblox `assetId: 82305572878613`).
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Door-Ripper Mixamo IK Arm Twist & Spine Candy-Wrapper Fix
- **Summary of Changes:**
  - **Fixed 4 Mixamo `Bone.Transform` IK Bugs (`StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController`):**
    1. Replaced `rootRot * ...` spine calls with incremental world-axis deltas (`makeCharDelta`) summing to `1.0x` across `Spine -> Spine1 -> Spine2` (leaving `Hips` at identity rotation) and derived semantic `torsoRefCF` from `rootCF.Rotation * torsoAnim` instead of raw Mixamo bone axes — eliminating the candy-wrapper twig torso pinch.
    2. Unified `restUpAxes` caching in `createRig()` to the **joint apex** (`-fwd0` backward elbow tip for arms, `+fwd0` forward kneecap for legs) and switched `solveSkinned2BoneIK` from `-poleOrtho.Unit` to `+poleOrtho.Unit` — eliminating 180° leg/arm twists.
    3. Switched arm `elbowPoleL/R` to outward + back + **down** (`±Right * 0.72 - Fwd * 0.55 - Up * 0.52`), offset wrist IK targets `0.45` studs back, and left `LeftHand`/`RightHand` at `CFrame.identity` (curling fingers cleanly via `setHandCurl`).
    4. Applied `Neck` (`35%`) + `Head` (`65%`) look tracking via incremental `makeHeadDelta` world-axis deltas.
  - **Verification & Documentation:** Verified in Play Solo (`Spine2-vs-Hips Euler=(25.0°, 0.3°, -0.3°)`, `L/R Elbow-Shoulder dY=-0.82/-0.88`, forward knees, `0` game script errors, visually confirmed clean in `door_ripper_fixed_threat`), saved to Team Create, and permanently documented in Vault `[[Lesson - Mixamo Skinned IK Arm Twist and Spine Candy-Wrapper Bug]]`, `LESSONS.md`, and `CHANGELOG.md`.
- **Studio Paths Modified/Created:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Door-Ripper V2 Overhaul (Quadruped Sprint, Hull-Puncture Cling, Window Smash, Side-Ram & Roof Ambush)
- **Summary of Changes:**
  - **1. Quadruped All-4s Flank Sprint -> Bipedal Rear-Up & Leap (`DoorMonster` + `DoorMonsterController`):** In `Approach`, the Door-Ripper now sprints on all 4s (`-74°` horizontal torso pitch, alternating 4-limb gallop + asphalt spark bursts) beside the left flank, then rears up onto both hind legs (`u: 0.68..0.80`) before leaping onto the van hull.
  - **2. Zero-Floating 3-Point Hull-Puncture Cling & Persistent Claw Scars (`DoorMonster` + `DoorMonsterController`):** Locks both feet into `DoorLowerL` / rear cab wall and its left claw into the cab roof-gutter (`DoorPunctureSeq` triggers orange `MetalSparks`, metallic crunch, and 3 persistent `DoorRipperClawScar` gouges on `DoorLowerL`) with chassis-inertia sway.
  - **3. Window Smash, Blind Handle-Groping & Steering Sabotage (`DoorMonster` + `DoorMonsterController` + `VanController`):** Punches straight through `SideGlassL` at `0.58s` (`_shatterVanGlass`), sweeps its right arm blindly inside the cab hunting for the interior latch while twitching its fingers (`Fight Arm!` prompt, window-roll pinch bonus `+0.18`), and periodically jerks the steering wheel left (`DoorSteerPull = -1`).
  - **4. Highway Side-Ram / Rollover Crash (`DoorMonster` + `VanController`):** Alternate `SideRam` attack (`~38%` chance at speed >= 22; countered by Boost `[Q]`, Horn `[H]`, or right swerve) delivers a lateral + roll impulse (`DoorRamImpulseSeq`) via `VanController` (with existing `FLIP VAN` recovery preventing softlocks) and climbs onto the tipped side door if rolled.
  - **5. Roof Ambush & Brake-Check Counter (`DoorMonster` + `DoorMonsterController` + `VanController`):** When repelled at speed, `38%` chance to scramble onto `CabRoof` and drop upside-down over `Windshield`; slamming brakes `[S]`/`[B]` triggers `BrakeCheck` -> `BrakeFlung` off the hood, or failing shatters `Windshield` and drops back to the door.
  - **6. Co-op Gun Hitboxes (`MonsterService`):** Expanded shootable spheres across `Approach`, `SideRam`, `Threat` (including interior arm hitbox when `DoorWindowSmashed`), `RoofAmbush`, `CrawlingCab`, and `Ripping`.
- **Verification:** Tested `Approach` (`Spine2.Up.Y=0.38`), `Threat` (`Spine2-vs-Hips=(-13.7°, -4.2°, 5.4°)`, `Scars=3`, anchored feet/left hand, right hand inside broken window), `RoofAmbush`, `SideRam`, `BrakeFlung`, `CrawlingCab`, `Ripping`, and `Repelled` in Play Solo with **`0` game script errors** and saved to Team Create.
- **Studio Paths Modified/Created:** `ServerStorage.Modules.Monsters.DoorMonster`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController`, `StarterPlayer.StarterPlayerScripts.Client.Controllers.VanController`, `ServerScriptService.Server.Services.MonsterService`.
- **New Dependencies:** Replicated `DeliveryVan` attributes `DoorAttackKind`, `DoorWindowSmashed`, `DoorSteerPull`, `DoorRamImpulseSeq`, `DoorPunctureSeq`, `VanBoosting`.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Door-Ripper Animation Rework & Strict Visual QA Gate
- **Summary of Changes:**
  - **Hips-Anchored Animation Rework (`StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController`):**
    - Cached `hipsOffsetLocal` (`(0, 4.14, 0.24)`) in `createRig()` and added `rootFromHips(hipsCF, hipsOffsetLocal)` so large pitches (`-82°` quadruped gallop, `-156°` upside-down windshield hang) rotate cleanly around `Hips` without `ToEulerAnglesYXZ` gimbal wrap or height drift.
    - Added per-state custom pole vectors (`customElbowPoleL/R`, `customKneePoleL/R`) and `useTorsoHeadUp` with widened head pitch clamp (`-48°..+72°`).
    - Redid `Approach` (true low-slung all-4s quadruped gallop `HipsY=4.47, LHandY=2.77, LFootY=2.99` -> bipedal rear-up onto both legs -> hull leap), `SideRam` (low all-4s shoulder slam), `Threat` (deeply crouched spider cling with outward bent knees, left claw hooked on upper window frame, pale skull positioned right at the broken window opening, right arm reaching deep inside the cab), and `RoofAmbush` (all-4s roof scramble -> true `-156°` upside-down windshield hang with feet anchored on `CabRoof`, inverted pale skull centered in upper windshield, and both claws slapping the glass).
  - **Visual QA Gate & Documentation:** Visually verified unobstructed exterior & interior Play Solo screenshots (`door_qa_3_cling_out`, `door_qa_3_cling_in`, `door_qa_4_roof_out`, `door_qa_4_roof_in`) with **`0` game script errors**, saved to Team Create, and added the Mandatory Unobstructed Visual Animation QA Gate rule to `LESSONS.md` and Vault `[[Lesson - Mixamo Skinned IK Arm Twist and Spine Candy-Wrapper Bug]]`.
- **Studio Paths Modified/Created:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

## 2026-12-23 — Antigravity — Door-Ripper Animation Polish (Bounding Crawl, Sailing Side-Cling & Zero-Clip Windshield Hang)
- **Summary of Changes (`StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController`):**
  - **1. 5-Keyframe Predatory Bounding Crawl (`sampleBoundPose` in `Approach` & `SideRam`):** Replaced the stiff quadruped stride with a smooth 5-keyframe bounding gallop (`Extended Stretch -> Front-Hand Catch -> Deep Spine Coil -> Hind-Foot Plant -> Explosive Launch`), keeping knees bent forward toward the chest and elbows back toward the hips with zero leg twist.
  - **2. "Sailing Pose" Side-Cling + Chaotic Erratic Left-Arm Slamming (`Threat`):**
    - Switched roof hold to **RIGHT ARM** (`(-4.85, 7.65, -5.25)`), braced **RIGHT LEG** on `StepL` (`(-5.45, 0.85, -5.85)`) with outward/upward knee pole (`-hFwd * 0.25 + hRight * 0.70 + hUp * 0.65`) for 100% door clearance, and left **LEFT LEG** hanging free in the wind (`(-7.15, 1.35 + swing, -6.90 + swing)`).
    - Switched **LEFT ARM** to smash `SideGlassL` (`0..0.58s`) and then violently cock back, slam, and slap erratically up and down across 6 high/low interior `SLAP_TARGETS` (`0.30s` cycle with open-to-clawed finger snap and slap audio).
  - **3. Zero-Clipping Upside-Down Windshield Hang (`RoofAmbush`):** Pushed `Hips` forward to `(0.0, 8.65, -11.55)` at `-152°` pitch so the inverted skull (`(0, 6.78, -12.55)`) and both claws stay strictly outside `Windshield` (`Z = -11.54`) with zero cab/mirror clipping.
- **Verification:** Passed unobstructed Play Solo Visual QA (`qa_crawl_stretch_fixed`, `qa_sail_out_v2`, `qa_roof_out`, `qa_roof_in`) with **`0` game script errors** and saved to Team Create.
- **Studio Paths Modified/Created:** `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController`.
- **New Dependencies:** None.
- **Next Steps / Known Issues:** None.

### 2026-12-23 — Door-Ripper `Approach` Forward-Facing Fix
- **Root Cause:** In `StarterPlayer.StarterPlayerScripts.Client.Controllers.DoorMonsterController` (`stepPose` -> `Approach`), `yawTowardVan` was computed as `math.atan2(-lx, -lz)` using the monster's local position `(-lx, -lz)` instead of its travel delta `(-dx, -dz)`, causing it to face away from `DeliveryVan` while bounding up to the driver door.
- **Fix:** Updated `yawTowardVan` to `math.atan2(-dx, -dz)` (`dx = 15.8` for `SideRam` / `16.5` otherwise, `dz = -17.8`).
- **Verification:** Verified in Play Solo (`0` game script errors, `(HeadPos - HipsPos):Dot(vanDoorPos - HipsPos) = 30.934 > 0`) and visually inspected unobstructed Client screenshot `qa_approach_forward` confirming head-first bounding toward the left driver door before saving.

### 2026-12-23 — Porch Lurker (`Monster9_PorchLurker`) Skinned PBR Upgrade (`assetId: 138546238270700`)
- **Meshy Bald-Skull PBR Sculpt + Mixamo Rig:** Generated a clean bald-skull T-pose reference via `image_to_image` (`01a2a55b-61c7-77ec-8a02-9411cee5da49`), converted to 2K PBR 3D mesh via `image_to_3d` (`01a2a55c-4748-7063-92b1-430fe4cbace0`, `meshy-7.5` + `meshy-7`, 15k tris), checked (`01a2a55d-93f4-75b9-8f0f-5ced6557710b`), and rigged with Mixamo fingers via `rig_model` (`01a2a55e-13e5-70c9-b303-719e2685c6ea`).
- **Blender Sparse Hair & Upload (`prep_porch_v3.py`):** Scaled to `8.05` studs, added 44 thin disheveled dark hair strands grounded via `BVHTree` onto the receding temples and back of the balding pale skull (leaving the high forehead, bony neck, and collarbones bare), packed `1024x1024` PBR maps, verified 4 Cycles QA renders, exported `Assets/Monsters/Monster9_PorchLurker_New.fbx`, and uploaded under Group `382676491` (`assetId: 138546238270700`).
- **Studio Assembly & Skinned IK (`PorchMonsterController`, `WristMenuController`):**
  - Replaced `ReplicatedStorage.Assets.Monsters.Monster9_PorchLurker` (legacy backed up to `Monster9_PorchLurker_Legacy`), placed `Workspace.MonsterModels.Monster9_PorchLurker_New` behind the legacy showcase model, and tucked glowing amber-red `EyeL`/`EyeR` (`0.052` Neon) inside the sunken eye sockets.
  - Added `"Monster9_PorchLurker"` to `WristMenuController.keepSkinnedMotors`.
  - Upgraded `PorchMonsterController` to drive the 72-bone Mixamo rig via twist-free `Bone.Transform` 2-bone IK (`solveSkinned2BoneIK`, downward/backward elbow poles, forward knee poles, `setHandCurl`, `applySpineDelta`, and `Head`-tracked `EyeL`/`EyeR`) across `Lurking` (`CrackedDoor`, `HallwayStalk`, `WindowPeek`, `UpperWindow`), `Lunging`, and `Retreating`.
- **Verification:** Passed Play Solo Visual QA (`qa_porch_lurk`, `qa_porch_window`, `qa_porch_lunge`, `qa_porch_retreat`, `hunchDot = 0.233 > 0`, `0` game script errors) and saved to Team Create.

### 2026-12-23 — Driving Overhaul (Suspension, Weight-Transfer Lean, Adaptive Headlights & Free-Mouse Chase Cam)
- **4-Wheel Spring-Damper Suspension & 3-Mode Headlights (`Workspace.DeliveryVan.VanDrive`):**
  - Mounted each wheel corner onto a vertical `WheelHub_*` (`PrismaticConstraint` `-0.45..0.55` + `SpringConstraint` tuned to `3.6 Hz`, `ζ = 0.68`) and boosted steering servo `AngularSpeed` to `8.5`.
  - Added `HeadlightNearRelay` (`-16`) alongside repositioned `HeadlightMidRelay` (`-38`) and `HeadlightFarRelay` (`-66`) for seamless illumination, cycled `HeadlightMode` (`Low -> High -> Off -> Low` via `[L]`) while keeping `HeadlightsOn` intact for monster compatibility, and added `BrakeGlowL`/`BrakeGlowR` `PointLight`s to `TailLightL`/`R`.
- **Smooth Handling, Weight-Transfer Lean, Adaptive Lights & Free-Mouse Chase Cam (`VanController`):**
  - Added `AIR_GRACE_TIME = 0.18s` coyote-time traction, smoothed `STEER_OUT = 6.2`, progressive slip-angle lateral grip, drift counter-steer assist, and `>= 0.8s` drift-exit turbo surge (`+26` studs/s + `DriftSurgeSpoolSFX` + `+4°` FOV).
  - Added critically damped 2nd-order roll/pitch springs (`targetRoll` up to `±9.5°` on turns/drifts; `targetPitch` nose-up on launch, nose-down on braking).
  - Bound `VanAdaptiveLightsStep` (`RenderStepped` at `Camera + 1`) for zero-lag velocity lead, `±18°` cornering swivel, and horizon pitch stabilization across all 3 headlight relay tiers + volumetric beams.
  - Upgraded `[V]` 3rd-person chase cam (and Remote Van Mode 2) with free-mouse soft-turn (`±25°` yaw / `±11°` pitch with `10%` deadzone, keeping RMB 360° orbit), velocity-heading drift follow, camera bank/pullback/gear-kick juice, and auto-elevated reverse docking assist.
- **Slip-Driven Drift FX & Tail-Lights (`VanImmersionController`):**
  - Wired `VanBraking` (bright crimson Neon + `BrakeGlow`) and `VanReversing` (bright white Neon + `BrakeGlow`), plus continuous slip-angle tire smoke, skid marks, pitch-modulated tire screech on asphalt, and brown dust plumes on grass/dirt.
- **Verification:** Verified in Play Solo (`springs=4, prisms=4, hlMode=Low, relays=true/true/true, brakeGlow=true`, adaptive headlight swivel `midX=5.81 / farX=10.09`, visual QA `qa_drive_turn_lean` & `qa_drive_lights_brake`, `0` game script errors) and saved to Team Create.

### 2026-12-23 — Van Stability Fix: Rigid Wheel Drivetrain + Massless `BodyLeanJoint` (`Motor6D`)
- **Root Cause:** High-stiffness `SpringConstraint` + `PrismaticConstraint` suspension on `Massless = true` `WheelHub_*` / `Knuckle_*` parts caused PGS solver instability on spawn (wheel scatter, flipping, and despawning).
- **Fix (`Workspace.DeliveryVan.VanDrive` & `VanController`):**
  - Restored the rigid `Knuckle_*` (`Density = 8`) + `Motor_*` / `Steer_*` wheel mounts directly on `Chassis` (`Density = 18.0`) so all 4 tires stay planted flat on the road with zero physics bounce or explosions.
  - Added a massless `BodyRoot` + `BodyLeanJoint` (`Motor6D` on `Chassis`) carrying all non-wheel body parts (`Massless = true`) and door/cab joints, driven smoothly in `VanController` (`RenderStepped` via `BodyLeanJoint.Transform` around a `-1.2` low roll center) for realistic weight-transfer body roll/pitch without affecting `Chassis` stability.
- **Verification:** Verified stationary garage spawn stability in Play Solo (`2.5s` settle: `vel = 0.000`, `ang = 0.000`, `upDot = 1.0000`, `wheels = 4`, `maxWheelYErr = 0.001`), high-speed driving (`upDot = 0.9966..1.0000`), and `0` game script errors before saving (`v858`).

### 2026-12-24 — Driving Feel V2: Tuned Outward Lean, Auto-Follow 1st/3rd Cameras & `BodyRoot` Camera-Asset Welds
- **Tuned Handling, Fixed-Sign Outward Body Lean & `BodyLeanJoint.C0` (`VanController`):**
  - Fixed the sign-cancellation bug between `yawNow * fwd` and `steerHint` that previously cancelled ~60% of body roll, switched `VanAdaptiveLightsStep` from `BodyLeanJoint.Transform` to direct per-frame `BodyLeanJoint.C0` around `leanPivot = (0, -1.9, 0)` with roll-stabilized headlight relays, and tuned outward body lean to a crisp, realistic `±9.5°` on normal turns / `±13.8°` on drifts (`MAX_SPEED = 108`, `ACCEL_RATE = 3.2`, `GRIP = 6.8`, `DRIFT_DRAG = 0.14`, punchy low-speed launch assist, and drift momentum carry).
- **1st-Person & 3rd-Person Delayed Auto-Follow Cameras (`VanController`):**
  - Added a pre/post `RenderStepped` yaw accumulator (`VanFpAutoYawPre` at `Camera - 4` + `VAN_CAM_STEP_NAME` at `Camera + 2`) so 1st-person cab driving smoothly auto-follows the van's heading around turns (`FP_YAW_FOLLOW_RATE = 4.6`) with gentle idle recentering (`FP_RECENTER_DELAY = 0.55s`), without fighting mouse look or `LockFirstPerson`.
  - Tightened 3rd-person chase framing (`CHASE_DISTANCE = 24.5`, `CHASE_HEIGHT = 8.6`) with elastic delayed yaw follow (`CHASE_YAW_SMOOTH_TURN = 3.5`, `STRAIGHT = 5.5`), subtle lateral swing-out lag (`chaseLatLag`), and a level horizon (`0.06` roll). Fixed forward local declaration of `keptLookUntil` before `enterVanCamera`.
- **`BodyRoot` Welds for Camera Assets & Van Accessories (`VanBuildService`, `ContractService`, `CardUpgradeController`, `VanCamController`):**
  - Welded `PlacedVanModules` (`Camera`, `CamMonitor_T1`, `Screen_T1_Basic`, etc.), `ContractCorkboard`, and `UpgradeCardRack` to `BodyRoot` instead of `Chassis` so mounted camera assets and monitors lean 1:1 with the van body, and fixed `invCF` declaration order in `VanCamController`.
- **Verification:** Verified in Play Solo (`Stationary: vel=0.000, upDot=1.0000, wheels=4, maxWheelYErr=0.002`, `chassisWelds=0`, `Test2_3P: spd=93.0, leanRollDeg=-8.32, bodyRootRoll=-8.28, placedCamRoll=8.28, camYawLagDeg=20.57, upDot=1.0000`, `qa_van_lean_and_cam` visual QA, `0` game script errors) and saved to Team Create (`v865`).

### 2026-12-24 — Tight Claustrophobic Forest Highway & Roadside Lighting Overhaul
- **Single-Corridor Highway (`ServerStorage.Modules.ProceduralRoadGraph`):**
  - Tightened corridor bounds (`MIN_GX = -3`, `MAX_GX = 3`), disabled sprawling multi-branch/roundabout/crossroads/blockade formations (`_tryTryBypassLoop` early return), and converted all main-spine turns to smooth sweeping 2x2 `Road_SCurve` and `Road_WideTurn90` bends (`0` sharp `Turn90` corners, `0` unused side turns leaving gaps).
- **Dense Road-Edge Tree Walls & Upgraded Road Lighting (`ServerStorage.Modules.ChunkBuilder`):**
  - Added `spawnRoadEdgeTree` and `spawnGlowingRoadBollard` helpers. Populated `8–10` tightly clustered trees per open road side (`±35.8..49.0` studs) plus low bramble/dead-grass underbrush directly inside `BuildRoadChunk`, and added full curb-hugging tree walls + pocket fills + 4 staggered streetlamps + 4 glowing `Infra_ChevronSign`s + glowing edge bollards to `SCurve` and `WideTurn90` 2x2 formations (plus 2 staggered streetlamps & glowing bollards on `Bridge` approaches and straightaways).
  - Boosted `BuildForestChunk` Ring 1 (`15–18` trees, road-biased), Ring 2 (`11–14`), and Ring 3 (`7–9`) density to form an opaque dark forest wall, while capping `FlexEditableTree` tags (`<= 1` per road/Ring-1 chunk) and tuning `TreeFlexController` (`MAX_ACTIVE = 6`, `ACTIVE_RANGE = 150`) to eliminate `EditableMesh` memory budget warnings.
- **Verification:** Verified across 5 seeds (`101, 202, 303, 404, 505`: `0` branches/T/Cross/Roundabout/`Turn90`, `SCurve=8..12`, `Wide90=6..10`, `gx=[-3..3]`, `stops=3`, `manors=2`, `depot=OK`), live Play Solo streamed audit (`roadChunks=20`, `forestChunks=118`, `roadTrees=244`, `forestTrees=1349`, `lamps=27`, `bollards=83`, `chevrons=12`, `asphaltHits=0`), high-res visual QA (`qa_road_straight_2`, `qa_road_curve`, `qa_road_overview`), `0` game script errors, `0` `EditableMesh` warnings, and saved to Team Create (`v866`).

### 2026-12-24 — Deep-Forest Houses & Winding Woodland Trails
- **Deep-Forest House Placement (`ServerStorage.Modules.ProceduralRoadGraph`):**
  - Extended `HouseSlot` with `IsDeepForest`, `ForestDepth` (`158–196` studs off road center), and `PathCurveSign`, and updated `_tryAssignHouse` so ~55% of eligible houses (including delivery stops) spawn deep in the Ring-2 woods when clear of bridges (`_hasNearbyBridge`) and nearby roads (`>= 64` studs).
  - Updated `AssignShiftHauntedManors` to prefer non-deep-forest stops first for Haunted Manor promotion so deep-forest delivery stops remain genuine woodland deliveries.
- **Winding Dirt Trails, Trailhead Signs & Flat Clearances (`ServerStorage.Modules.ChunkBuilder`):**
  - Added `getDeepForestPathPoint` and `buildDeepForestPath` to generate a 14-segment winding mud trail, 20 slate stepping stones, a weathered wooden trailhead address/lantern sign (`<ADDRESS> / WOODLAND TRAIL ->`), roadside mailbox, 3 warm trail lantern stakes, flanking brambles (`9.5..12.5` studs off trail), and a muddy yard clearing pad.
  - Tightened the roadside tree opening (`math.abs(zOff) >= 13`) and bollard framing (`{ -34, -14, 14, 34 }`) around deep-forest trailheads, and kept all deep-forest house/path cells flat (`GetForestSlabYOffset = 0`) and free of `RollingHillMound`s, trees, and underbrush (`avoidPoints` `Radius = 16.5` along 7 path samples + `Radius = 44` clearing).
- **Verification:** Verified across 5 seeds (`deepH = 4..9` per seed, `depth = [158..196]`, `manors = 2`, `depot = OK`), live Play Solo `Road_0_2` delivery stop #1 (`segs = 14`, `overlaps = 0`, `padId = 1`), high-res visual QA (`qa_deep_trailhead`, `qa_deep_overview`), `0` game script errors, and saved to Team Create.

### 2026-12-24 — Deeper Randomized Forest Houses + Smooth Roblox Terrain + Slope-Aligned Trees & Roots
- **Deeper Randomized Forest Houses (`ServerStorage.Modules.ProceduralRoadGraph`):**
  - Expanded `_tryAssignHouse` deep-forest depth into 3 randomized tiers spanning **`135–320` studs** (`135–195`, `196–260`, `261–320`, occupying 2–3 cells deep with world-space `>= 64`-stud road clearance around both the house and trail midpoint).
- **Smooth Roblox Terrain Engine (`ServerStorage.Modules.ChunkBuilder` & `MapService`):**
  - Expanded `ChunkBuilder.FOREST_BORDER_RADIUS` to `4` (`400` studs) to enclose `320`-stud deep-forest houses.
  - Replaced flat `GrassGround` parts, `ElevationSlopeWedge`s, `RollingHillMound`s, and glass/wedge `BridgeWater` parts with continuous analytical Perlin heightfield Terrain (`Workspace.Terrain:WriteVoxels` on exact non-overlapping `25 x 13 x 25` 4-stud voxel chunks, cleaned via `FillRegion(..., Air)` on `ReleaseChunk`).
  - Carved smooth `Mud` woodland trails (with scaled S-meander, stepping stones, and 3–6 trail lanterns), `Ground` flats under houses/roads (aligned `-2.0` voxel iso-surface so zero grass or Terrain pokes through asphalt), and real Terrain `Water` troughs under `Bridge`s.
  - Updated `MapService`, `WulverMonster`, `ChaseMonsterController`, and `AtmosphereCameraController` for `Terrain` ground detection and seamless `StartAreaGround` overlap.
- **Procedural Slope-Aligned Trees & Root Spurs (`ServerStorage.Modules.ChunkBuilder`):**
  - Added `sampleTerrainHeightAndNormalWithContext`, `buildSlopeAlignedCFrame`, and `spawnTerrainRootFlare` to tilt trees organically with hillsides, sink downhill trunk bases so roots never float, align floor props/landmarks/stepping stones to terrain normals, and spawn 2–3 terrain-hugging mossy wood `TerrainRootSpur`s on sloped/roadside trees.
- **Verification:** Verified across 5 seeds (`depth = [163..318]`, `tiers` across all 3 bands, `manors = 2`, `depot = OK`), live Play Solo audit (`Terrain cells = 475,826`, `slabs/hills/wedges = 0`, `spurs = 1,738`, `tiltedTrees = 535/1,704`, `roadTerrainPokes = 0`, `sampleHillHitY = 5.59`, `Road_1_8` ~260-stud `DeepForestPath`), high-res visual QA (`qa_terrain_road_clean`, `qa_terrain_deep_trail`, `qa_terrain_overview`), `0` game script errors, `0` `EditableMesh` warnings, and saved to Team Create.

### 2026-12-24 — Light-Driven Colossal ("Do Not Stop" Edition): Darkness Spawns, Bulb Heat, Light Decay, Domino Blackout & Road Flares
- **Darkness-Only Colossal Spawns & Safe-Light Sanctuary (`LightSystemService`, `ChaseMonster`, `MonsterService`):**
  - Replaced the 4-minute idle Colossal timer with a light-vs-darkness survival loop: the Colossal (`Monster6_Skinwalker`) now ONLY builds `DarknessExposure` (`4.0s` warning buildup) and spawns when the van is in **total darkness** (`VanInSafeLight == false`), and staying inside functional safe light during an active (non-Blackout) chase sears/banishes it (`ChaseLightBurnAlpha` over `3.4s`, `-12` studs/s slow).
  - Fixed `ChaseMonster:Update` so passive `PorchMonster` lurking (`PorchThreatActive`) no longer suppresses highway `DarknessExposure` (only active `PorchMonsterState == "Lunging"` pauses it).
  - Functional safe lights: Van Headlights (`Low`/`High` when not overheated/blacked-out), intact `WorldStreetlamp`s, intact `WorldPorchLight`s, intact deep-forest `WorldTrailLantern`s, active `ActiveSafeFlare`s, and the `FactoryDepot` floodlights. Cab light, tail/brake lights, and personal flashlights never protect.
- **Dark Highway Dead Zones & Synced Bollards (`ProceduralRoadGraph`, `ChunkBuilder`):**
  - Added `IsDarkZone` on ~30% of non-house road cells (`Gz >= 4`), spawning dead 3–4 cell highway stretches (`LightOut = true`) with dark `WorldStreetlamp`s and `WorldRoadBollard`s; blowing out any streetlamp pops its chunk's bollards in sync.
- **Headlight Bulb Heat, Overheat & Crash Shorts (`VanDrive`, `LightSystemService`, `LightStatusController`):**
  - Continuous headlight use builds `HeadlightHeat` (`Low` `+1.85%/s`, `High` `+3.70%/s`; Off cools `-11.5%/s` or `-7.7%/s` during lockout), flickers at `75–99%` (`HeadlightsFlickering`), blows out at `100%` (`HeadlightsOverheated` until cooled to `0%`), and spikes `+18%` heat + `1.6s` short on front crashes (`DmgHeadlights >= 8`).
- **Lingering Light Decay & Domino Blackout Overtime (`LightSystemService`, `ShiftService`):**
  - **Post-Delivery & Idle Decay:** Delivered stops stay lit briefly before porch lights flicker (`22s`) and pop (`28s`), followed by sequential `WorldTrailLantern` burnout from **house -> road** (`2.0s` apart); idling under streetlamps away from undelivered stops flickers (`32s`) and pops (`42s`); during active chases, the Colossal shatters intact streetlamps within `46` studs behind the van.
  - **Shift Failure Domino Blackout (Option B):** Entering `Return` after timeout/missed stops triggers `TriggerDominoBlackout(currentDepot)` — permanently shorting headlights (`HeadlightsBlackout = true`, leaving cab + brake lights), cascading a `0.16s`-batched blackout across all loaded streetlamps/bollards/porches/lanterns, and launching relentless `BlackoutHunt` (`~4.5s` delay) until the crew reaches the lit Relocated Factory Depot (`25%` Late Hazard Penalty on survival).
- **Emergency Road Flares & `PixelGame_LightStatus` HUD (`CombatService`, `SalvageService`, `HotbarController`, `LightStatusController`, `NetDefs`):**
  - Added `1` starting `RoadFlareCharges` (`max 3`, `55%` drop chance in roadside `SalvageChest`s), usable from Hotbar `[3]` Misc on foot or `[G]` while seated in the van (`LightSystemAction` -> `ThrowEmergencyFlare`), spawning a `20s` `42`-stud crimson `ActiveSafeFlare` sanctuary that staggers/pushes back the Colossal (`+22` studs + `3.2s` slow).
  - Built standalone `PixelGame_LightStatus` HUD (`LightStatusController`) showing live Safe Light / Darkness / Searing / Blackout Hunt state, Bulb Heat bar, `[G] FLARE xN` counter, live headlight flicker, and 3D spark/pop `LightBlackoutFX` without touching `DeathScreenGui` or `SpeedoPanel`.
- **Verification:** Verified end-to-end in Play Solo (`Streetlamp` sanctuary `Safe=true`, total darkness `DarknessExposure -> ChaseActive=true Reason=Darkness`, Emergency Road Flare toss `Safe=true Src=Flare -> Evaded`, Domino Blackout `LampsOut=49/49 HLBlackout=true BlackoutHunt=true`, high-res visual QA of `PixelGame_LightStatus` + `BlackoutHunt` HUDs, `0` game script errors) and saved to Team Create (`v874`).

### 2026-12-24 — Sustained Dark-Corridor Colossal Chases, Forward Roar Domino, Lamp Javelin, Curb-Skid & Front-of-Van Ambush
- **Longer Dark Highway Stretches (`ServerStorage.Modules.ProceduralRoadGraph`):**
  - Expanded `IsDarkZone` cadence (`((spineIndex + 5) % 16) >= 9`, `7` consecutive dark cells / `~700` studs) while keeping delivery stop houses and depots lit.
- **Sanctuary-Only Banish & Spawn-Roar Forward Streetlamp Domino (`LightSystemService`, `ChaseMonster`, `MonsterService`, `LightStatusController`):**
  - Split light safety into `VanInSafeLight` (includes Headlights to prevent `DarknessExposure` spawns) vs. `VanInSanctuaryLight` (world sanctuaries ONLY: `Depot`, `Flare`, `Porch`, `Trail`, `Streetlamp`). Headlights no longer banish an active chase; High Beams slow the Colossal by `-10` studs/s (`"HIGH BEAMS SLOWING — REACH SANCTUARY!"` in `PixelGame_LightStatus`).
  - Added `TriggerRoarAheadDomino()` triggered on `OnChaserHerald`: cascades a `0.14s`-batched streetlamp/bollard blackout ahead of the van, stopping cleanly before the next lit undelivered Delivery House.
- **Streetlamp Javelin Throw (`LampThrow` — `ChaseMonster`, `ChaseMonsterController`, `LightSystemService`):**
  - Added `FindAheadIntactStreetlamp` and `BlowOutStreetlampsNear`: when intact streetlamps lie ahead during `Chasing`, the Colossal rips up a streetlamp and hurls `SkinwalkerThrownLamp` overhead in a ballistic javelin arc to shatter the target streetlamp & its synced bollards (no electrified lane hazard).
- **Reckless Lunge -> Curb/Forest Slip (`LungeSlip`) & Front-of-Van Overshoot Ambush (`FrontAmbush`):**
  - Added `LungeSlip` (`Lunging` burst -> `CurbSkid` sideways slide at `±42` lateral studs shearing off nearby streetlamps via `BlowOutStreetlampsNear`, OR overshooting ahead into `FrontAmbush`).
  - Added `FrontAmbush` with 2 attacks: `FrontSlam` (single-lane fist slam with crimson `FrontSlamTelegraph`) and `ArmSweepRamp` (wide sweeping arm behind a diegetic torn-up `Road_ColossalAsphaltRamp` `WedgePart` + `VanController` ramp launch assist and airborne auto-leveling), plus `[L]` High-Beam (`+20%` bulb heat spike) / `[H]` Horn blind counterplay (`FrontPhase = "Blinded"`).
  - Added Cmdr test subcommands (`chasemonster lamp | slip | frontslam | frontsweep`) in `chasemonsterServer`.
- **Verification:** Verified in Play Solo (`0` game script errors): `Darkness` spawn + Sanctuary-only banish (`HighBeam: Safe=true Sanctuary=false BurnAlpha=0.00`), `LampThrow` (`kind=LampThrow propDuring=true propAfter=false`), `LungeSlip` (`Lunging -> CurbSkid`, `lat=42.0`), and `ArmSweepRamp` WedgePart (`frontY=1.81 < backY=5.11`, ramp jump `startY=5.1 -> peakY=25.2`, `minUpDot=0.877`), and saved to Team Create.

### 2026-12-24 — Dodgeable Ahead `CarThrow` / `LaneSlam` (Zero Van Stall) & Van-Swallow Crew-Inside Fix (`v878`)
- **Dodgeable Ahead `CarThrow` & `LaneSlam` (`ChaseMonster`, `ChaseMonsterController`, `chasemonsterServer`):**
  - Updated `ChaseMonster` so `CarThrow` (`78–138` studs ahead) and `LaneSlam` (`62–108` studs ahead) lock `ChaseHazardTargetPos` in a single lane (`±10.5` studs) well ahead of the van with a pulsing `CarThrowLandingRing` telegraph (`ChaseMonsterController`), allowing players to steer around the impact zone (`"CLEAN DODGE!"`).
  - Removed forward van speed cuts / stalls / monster distance jumps on hit—striking the hazard now applies only a pure-lateral client impulse (`ChaseFrontImpulseVec`). Added `chasemonster car` / `carthrow` Cmdr alias.
- **Eat Crew Inside the Van (`ChaseMonster`, `VanDrive`, `VanController`, `ChaseMonsterController`):**
  - Updated `ChaseMonster` `Ramming` state (`Swallowing` / `Swallowed`, `DevourTotalSeconds = 4.4`) so seated/in-van crew remain inside the van (`ChaserEatenInVan = true`) instead of being ejected onto the road, blocked `[Space]` `LeaveSeat` during `Swallowing`/`Swallowed` in `VanDrive` and `VanController`, killed inside-van crew at `3.85s` inside the swallowed van, and only triggered `HuntingPlayers` if alive teammates remain outside.
  - Restored the original `ChaseMonsterController` / `VanController` camera positions and `VanSwallowed` `triggerSwallowBlackout(1.2, 0.75)` before saving (`v878`).

### 2026-12-24 — Admin-Only Gating for Selected Monsters (`v879`)
- **Disabled Natural Spawning (Scripts, Assets & Controllers Preserved):**
  - Gated natural spawns behind `Config.NaturalSpawnEnabled = false` in `WindowMonster`, `StareMonster` (added `_forced` tracking so admin spawns also work during `Prep`), `PhantomSemiMonster` (also removed from `MonsterService` Tier 2 Fear Escalation), `GremlinMonster`, and `CargoMonster`.
  - Gated `HitchhikerMonster` natural `"Shoulder"` variant behind `Config.NaturalShoulderEnabled = false` (natural spawns roll `"Middle"` only; `hitchhiker shoulder` still spawns `"Shoulder"`).
  - Excluded `MothmanOmen` from natural contract drafts (`ContractDefs.DisabledNaturalContracts`, `ContractService:StartRoundDraft`), removed Mothman from `IntoTheFog` natural spawning/debuff text, and switched `ContractController` Mothman rendering to `Workspace.AdminMothmanActive` / `AdminMothmanSeq`.
- **Admin Spawning (`MonsterService`, `Cmdr`, `WristMenuController`):**
  - Added `MonsterService:HandleMothman(action)`, new Cmdr command pair `ServerScriptService.Cmdr.Commands.mothman` + `mothmanServer` (`spawn | clear`), and Wrist Admin Panel entries for `Mothman` plus explicit `Spawn Shoulder Hitchhiker` / `Spawn Middle Hitchhiker` actions.
- **Verification:** Verified in Play Solo (`flagsOk=true`, `hhNat=(S:0,M:20)`, `contracts=(moth:0,bad:0)`, admin spawn/clear verified for `WindowMonster`, `StareMonster`, `PhantomSemiMonster`, `GremlinMonster`, `CargoMonster`, `Hitchhiker Shoulder`, and `Mothman` `Mothman3D`, `0` game script errors) and saved to Team Create (`v879`).

### 2026-12-25 — P.A.R.A.L.L.A.X. Stravant-Style Map Creator Plugin (`v883`)
- **Map Creator Engine (`ServerStorage.Modules.MapCreatorEngine`):**
  - Built a 3D Cubic Hermite spline road network engine (`ExtendFromNode`, `SampleSegmentSpline`, `UndoLastSegment`) using `HorrorKit_Roads` (`Road_Straight`, `Road_Cracked`, `Road_DamagedRough`, `Road_Bridge`).
  - Automatic per-segment roadside dressing: staggered `Infra_Streetlamp`s (`WorldStreetlamp`), `WorldRoadBollard`s, mud shoulders, outer-bend `Infra_ChevronSign` curve signs + guardrails, utility poles, and dense road-edge tree walls (auto-clearing house driveways & trailheads).
  - Manual & procedural support for terrain hills/canyons (`BakePreviewTerrain`, `ApplyProceduralElevation`, `Hill`/`Canyon`/`Flatten` brushes), delivery houses (`House_*` + `DropoffPad`s, Roadside or Deep-Forest `150–280` studs with `Mud` trails, trailhead sign, & `WorldTrailLantern`s), dark no-light stretches (`IsDark` -> `LightOut = true`), road props/obstacles (`Prop_CarWreck_Rusted`, `Prop_RustedBarrels`, `Landmark_PoliceRoadblock`, `Landmark_BurningWreck`, `SalvageChest`, `FuelPump`), and empty-world fill (smooth Terrain, detour spurs, multi-ring forest trees & creepy landmarks).
  - Non-destructive preview session (`Workspace.__ParallaxMapCreatorPreview` + `Workspace.Terrain:ReadVoxels` chunk snapshots) with mandatory `ConfirmSession` (saves model + `MapSpecData` `ModuleScript` to `ServerStorage.AuthoredMaps`) and `CancelSession` (erases preview & restores original terrain).
- **Studio Plugin UI & 3D Gizmos (`ServerStorage.Modules.MapCreatorPluginUI`, `ParallaxMapCreator.rbxmx`):**
  - Installed local Roblox Studio plugin (`%LOCALAPPDATA%\Roblox\Plugins\ParallaxMapCreator.rbxmx`) adding `"P.A.R.A.L.L.A.X. Tools" -> "Map Creator"` dock widget + Stravant-style 3D `CoreGui` viewport gizmos (clickable node spheres, `Handles` Move, `ArcHandles` Rotate, and floating Quick-Extend Cones for Straight, Curve L/R, Detour Branch, and Hill Up/Down).
  - Added Play Solo guard in `MapService` (`archiveLegacyMap`) to strip any leftover Edit preview or archive `Workspace.AuthoredMaps`.
- **Verification:** Visually verified in Edit mode (`MapCreator_StravantTip_v2`, `MapCreator_Overview_v2`), verified `Cancel()` cleanup + `Confirm()` (`MapSpecData` + `1127` descendants), verified in Play Solo (`0` game script errors), and saved to Team Create (`v883`).

### 2026-12-25 — P.A.R.A.L.L.A.X. Game Porter Plugin (`v887`)
- **Standalone Cross-Game Importer (`ServerStorage.Modules.GamePorterCore`, `%LOCALAPPDATA%\Roblox\Plugins\ParallaxGamePorter.rbxmx`):**
  - Built and installed a standalone Roblox Studio plugin (`"P.A.R.A.L.L.A.X. Tools" -> "Game Porter"`) that captures a 6-tab clickable catalog (`Monsters`, `Workspace`, `Scripts`, `Assets`, `UI`, `Lighting` — `100` items total) and persists it across places via chunked `plugin:SetSetting`.
  - Uses a Two-Pass Recursive Serializer & Reconstructor supporting `MeshPart` (`InsertService:CreateMeshPartAsync` with template caching), `Bone`, `SurfaceAppearance`, constraints/joints (`WeldConstraint`, `Motor6D`, `HingeConstraint`, `SpringConstraint`, etc.), `Script`/`LocalScript`/`ModuleScript`, `ScreenGui`s, `Lighting` properties & post-effects, `MaterialVariant`s, `SoundService` SFX, attributes, and `CollectionService` tags.
  - **Excludes Procedural Endless MapGen:** Hard-excludes `ProceduralRoadGraph`, `ChunkBuilder`, `ForestRoadMap`, `ProceduralMap`, `BackFogBarrier`, `ShiftGateBarrier`, `StartAreaGround`, and Studio scratch folders; automatically swaps `ServerScriptService.Server.Services.MapService` for a lightweight Static/Authored-Map `MapService` adapter (`GetDropoffPads`, `IsNearLightSource`, `GetGraph() -> nil`).
  - **Anti-Duplicate Protection:** Defaults to `OverwriteExisting = false`, merging existing `Folder`s and skipping any existing non-Folder child with matching `Name` + `ClassName` (plus `Lighting` `Sky`/`Atmosphere` singletons), with live `INSTALLED` / `PARTIAL` / `NOT INSTALLED` status badges per item.
- **TrafficService Safety Guard (`ServerScriptService.Server.Services.TrafficService`):**
  - Made `ProceduralRoadGraph` optional (`FindFirstChild("ProceduralRoadGraph")`) with fallback `DIRS` and early-return in `Start()` so ported `Server` scripts run cleanly in non-procedural places.
- **Verification:** Verified `CaptureCatalog()` (`100` items, zero excluded procedural nodes), sandbox import & anti-duplicate checks (`1st: created=299, skipped=0`; `2nd: created=0, skipped=3`; `3rd after delete: created=122, skipped=0`), Play Solo (`0` game script errors), and saved to Team Create (`v887`).

### 2026-12-25 — Map Creator Geometry Overhaul, Auto-Random Generator & Standalone Plugin (`v891`)
- **Seamless 3D Quad Road Ribbon (`ServerStorage.Modules.MapCreatorEngine`):**
  - Replaced overlapping `16`-stud rectangular `MeshPart` slices with a continuous 3D `fillTriangle3D` / `fillQuad3D` ribbon builder (fast planar-rectangle path on straightaways + `WedgePart` tessellation on curves/slopes) and circular-arc Hermite tangent scaling (`4 * R * tan(ang / 4)`), eliminating slope stair-steps, outer-turn V-gaps, and straight-road Z-clipping/UV borders.
  - Enforced a minimum safe turn arc radius (`R >= 44` studs), added `AutoSmoothNodePitches`, and clamped procedural elevation (`>= baseY`) with `-4.5`-stud road-bed terrain clearance so roads never dip below `Baseplate` or terrain.
  - Added `BranchDetourFromNode` (starts detours cleanly outside the `±25`-stud asphalt edge with a flush `DetourApron` and suppresses junction-mouth curbs/stripes) plus a global `buildRoadClearanceIndex` so guardrails, chevron signs, bollards, streetlamps, utility poles, and trees never spawn on any road or detour.
  - Added procedural fallback models/parts (`_testForceFallbackAssets` verified) so the plugin works standalone in any Roblox place without `ReplicatedStorage.Assets.MapModels`.
  - Added `MapCreatorEngine.GenerateRandomMap` to auto-generate a self-avoiding 16-segment highway with sweeping curves, sharp `58°–78°` turns, elevation, detours, houses, dark stretches, props, and world fill.
- **Sharp Turns, Random Map Button & Standalone `.rbxmx` (`ServerStorage.Modules.MapCreatorPluginUI`, `ParallaxMapCreator.rbxmx`):**
  - Added **`Procedurally Make Random Map (Auto)`**, **`Sharp Turn Left/Right (65°)`**, **`90° Turn Left/Right`**, and dual **`Detour Spur Left/Right`** buttons + 3D viewport quick-extend cones (`SharpLeft`/`SharpRight`/`DetourLeft`/`DetourRight`).
  - Embedded `MapCreatorEngine` and `MapCreatorPluginUI` directly inside `%LOCALAPPDATA%\Roblox\Plugins\ParallaxMapCreator.rbxmx` (UTF-8 without BOM) and fixed widget toggling via `uiMod.Toggle()` so the plugin opens and runs in any Roblox place.
- **Verification:** Verified blank-place fallback mode, straight-road single-part merge (`StraightDecks=1`), slope smoothness (`SlopeMisses=0`, `MaxD2Y < 0.25`), zero intruding roadside props (`IntrudingProps=0`), inspected Edit-mode screenshots (`qa_slope_closeup`, `qa_sharp_turn_closeup`, `qa_random_generated_map_v2`), verified Play Solo (`0` game script errors, `0` plugin load errors), and saved to Team Create (`v891`).

### 2026-12-25 — Game Porter: Sprint System Bundle & Full Server/Client Boot Fixes (`v893`)
- **Fixed Full-Game Boot Deadlock in Ported Places (`ServerStorage.Modules.GamePorterCore`, `ParallaxGamePorter.rbxmx`):**
  - Root cause: `CaptureCatalog()` previously missed `ServerStorage.Modules.Monsters` (due to monster-name mismatches like `Monster2_Window` → `WindowMonster` and `Monster16_Karnabo` → `KarnaboMonster`), causing `MonsterService` (`WaitForChild("WindowMonster")`) to yield indefinitely inside `ServiceList` before `Net`, `SprintService`, or `SprintController` could initialize.
  - Added `MONSTER_ALIASES` matching for all 17 monster bundles, included `ServerStorage.Modules.Monsters` + `ServerStorage.Data` inside `scripts_server_core` (plus standalone `scripts_ss_monsters`), and expanded the Static `MapService` adapter with all 4 `Signal`s (`OnDropoffPadSpawned`, `OnDropoffPadDespawning`, `OnHauntedManorSpawned`, `OnHauntedManorDespawning`) and depot/pad helper methods (`GetInitialDepotInfo`, `IsPositionInFactory`, `GetSpawnedDropoffPad`, `SetShiftGateActive`, etc.).
  - Guarded `ProceduralRoadGraph` in `ServerStorage.Modules.Monsters.ForestHunter` so `MonsterService` boots cleanly in non-procedural places.
- **Dedicated Standalone `Sprint System` Pack & Recursive `GetItemStatus`:**
  - Added `scripts_sprint_system` (`"Sprint System (Service + Controller + UI + Animate)"`) in the `Scripts` tab bundling `SprintService`, `Net`, `SprintController`, `NetController`, `Loader`, `UITheme`, `NetDefs`, `Shared.Config.Sprint`, `Packages.Signal`, `AssetCatalog`, `PixelGame_Stamina`, `Animate`, and guarded `SprintStandaloneBoot` / `SprintStandaloneClientBoot` scripts so Sprint works both standalone in a blank place and alongside full `Bootstrap`.
  - Updated `GetItemStatus` to recursively verify leaf instances inside `Folder` targets (eliminating false `INSTALLED` badges on partial folders) and added `KeyframeSequence`/`Keyframe`/`Pose`/`RemoteEvent` property support.
- **Verification:** Verified `CaptureCatalog()` (`102` items, `17` full monster bundles, `14` Sprint targets, `0` procedural mapgen nodes), Sprint sandbox import + anti-duplicate check (`1st: c=62, s=0`; `2nd: c=0, s=14`), Play Solo (`0` game script errors, `0` plugin load errors), and saved to Team Create (`v893`).

### 2026-12-25 — Game Porter: Fix 5x Double-Scaling Bug & Repair `"Test"` Place
- **Fixed Model Double-Scaling (`ParallaxGamePorter.rbxmx` / `GamePorterCore.lua`):**
  - Removed `props.__scale` / `Model:ScaleTo(...)` from `SerializeTree` and `ImportTree`. Because `BasePart.Size` and `CFrame` already include a `Model`'s Studio scale, calling `ScaleTo` after reconstructing the parts doubled the scale on every scaled model (`HorrorKit_Props` / `HorrorKit_Infrastructure` / `HorrorKit_Houses` / `HorrorKit_Roads` were `5x` too large, `Monster6_Skinwalker` `3.58x`, `Monster7_ForestHunter` `3.45x`, `DeliveryVan` `1.3x`, `PersonalUpgradeStation` `4.56x`, and `ChuteShop.ItemTemplates` `0.42x`).
- **Repaired `"Test"` (`placeId: 115499508557137`):**
  - Reset all `41` top-level double-scaled `Model` hierarchies (82 total scaled `Model` nodes) in `Workspace`, `ReplicatedStorage`, and `ServerStorage` back to `Scale = 1` (`remaining=0`), restoring `Infra_Streetlamp` (`38.66` studs), `TallTree_01_ShadowPine` (`43.00` studs), `House_A_Cabin` (`31.10` studs), and `DeliveryVan` (`34.12` studs) to exact `1x` scale.

### 2026-12-25 — Map Creator: Canonical Scale Guard & Permanent `"Test"` Repair (`v7`)
- **Permanent Template Scale Guard (`MapCreatorEngine` / `ParallaxMapCreator.rbxmx`):**
  - Added `CANONICAL_MAX_HEIGHT` and `getSafePartSize()` / `cloneAssetModel()` scale normalization in `MapCreatorEngine` so even if a place's `MapModels` kit has a scaled parent `Model` (e.g. `Scale = 5.0`), trees, streetlamps, utility poles, guardrails, chevron signs, and houses are automatically normalized to their canonical `1×` dimensions and can never spawn massive.
- **Repaired & Saved `"Test"` (`placeId: 115499508557137`):**
  - Reset all `41` top-level double-scaled `Model` hierarchies (`82` scaled `Model` nodes) in `Edit` mode (`remaining = 0`), visually verified the `1×` `DeliveryVan` & `Factory` scale, verified Play Solo (`0` game script errors, `98/98` preloaded assets), and saved `"Test"` to Team Create (`v7`) so the fix persists across Studio restarts.


### 2026-12-25 — Map Creator: Fix Detour Gaps, House Elevation, End-of-Shift Warehouse, Warehouse Grass/Walls & Confirm Visibility (`Test` `v12`)
- **Fixed All 5 Reported Map Creator Issues (`MapCreatorEngine.lua`, `MapCreatorPluginUI.lua`, `ParallaxMapCreator.rbxmx`):**
  1. **Detour Gaps & Corner Notches:** Updated `isNearOtherRoad` with `getConnectedSegIds()` so chained detour segments sharing a node no longer trim ~40 studs of asphalt out of each other, and fixed `DetourApron` vertex projection (`mBack`/`mFront`/`dFront`/`dBack`) to eliminate acute takeoff notches.
  2. **Houses Underground & Road-Spilling Terrain:** Removed the hardcoded `+14.0` Y offset in `buildHouses`, aligned every house's exact bounding-box bottom (`bbCF.Position.Y - bbSz.Y * 0.5`) flush to ground (`ROADSIDE_HOUSE_LATERAL = 70`), and enforced strict Road Priority in `BakePreviewTerrain` so `housePads` (`Radius = 32`, `BlendOuter = 44`) never overwrite road asphalt (`bestRoadDist <= ROAD_HALF_WIDTH + 2.0`).
  3. **End-of-Shift Warehouse:** Added `buildEndWarehouse()` at the final main-spine node (`getTerminalMainNode`), cloning `Workspace.Factory` (script-free, or building a matching procedural industrial depot when absent) with a flush asphalt threshold, illuminated `"SHIFT END // RETURN DEPOT"` bay sign, `ShiftEndZone` arrival trigger, and `EndShiftWarehouse` tag; kept the final main segment straight/flat/lit/house-free and restricted bridge water to interior slices (`IsBridgeInterior`).
  4. **Warehouse Interior Grass & Entrance Walls:** Added `collectWarehouseExclusions()` and `evalWarehouseExclusion()` for `Workspace.Factory`, `Workspace.StartArea`, and `EndWarehouse` (plus bay entrance aprons) so `BakePreviewTerrain` carves terrain cleanly below floor level and `buildSegment`/`buildWorldFillForest` skip trees and props inside/blocking warehouse entrances.
  5. **Confirm Keeps Assets Visible:** Defaulted `keepInWorkspaceOnConfirm = true` (`MapCreatorPluginUI.lua`) and `shouldKeep = (keepInWorkspace ~= false)` (`ConfirmSession`), keeping confirmed maps visible in `Workspace.AuthoredMaps.<Name>` alongside the `ServerStorage.AuthoredMaps.<Name>` backup.
- **Static `MapService` Integration (`Test`, `ServerScriptService.Server.Services.MapService`):**
  - Updated `ReserveAndRelocateDepot` to resolve `EndShiftWarehouse` / `EndWarehouse` and updated `IsPositionInFactory` to support `Folder` containers (`Factory`, `StartArea`) and `EndShiftWarehouse`.
- **Verification:** Verified in `"Test"` (`Edit` mode) with automated checks + 5 `screen_capture` visual inspections (detours 100% continuous, house above ground with clean road, EndWarehouse with `"SHIFT END // RETURN DEPOT"` sign, Start Factory zero grass/walls, post-Confirm `Workspace.AuthoredMaps` intact), Play Solo (`0` game script errors, `98/98` preloaded assets), and saved `"Test"` (`v12`).

### 2026-12-25 — Map Creator v3.0: Live Plugin Reload, Straight-Road Clearance, Trail Carving & House/Detour Polish (`Test` `v16`)
- **Reloaded Live Studio Plugin (`ParallaxMapCreator.rbxmx`):**
  - Rewrote `ParallaxMapCreator.rbxmx` in clean `<roblox>` CDATA format (no `<?xml>` header, UTF-8 without BOM) and reloaded `"Test"` (`close_place` → `open_place`), confirming `_G.ParallaxMapCreator.VERSION == "v3.0"` active in Studio.
- **Root-Cause Fixes (`MapCreatorEngine.lua`, `MapCreatorPluginUI.lua`):**
  - **Straight-Road `SampleSegmentSpline` Collapse:** Fixed `SampleSegmentSpline` so flat straight roads only collapse to 1 quad for mesh generation (`stepStuds == nil`), while `buildRoadClearanceIndex`, `BakePreviewTerrain`, `buildWorldFillForest`, and `ApplyProceduralHouses` always receive dense 8–10 stud samples—eliminating blind-spot trees, lamps, and terrain on straightaways.
  - **Walkable Deep-Forest Trails & House/Trail Clearance:** Added `buildHouseAndTrailClearance()` + `isBlockedByHouseOrTrail()` and `evalForestHillY()`. `BakePreviewTerrain` now carves walkable `Mud` trails cleanly through roadside shoulders/ridges (`bestTrailDist <= 9.5`, smooth blend `9.5..22.0`), deep-forest pads match surrounding hillside elevation (`PadY = evalForestHillY`), and `buildSegment`/`buildWorldFillForest` skip trees, poles, and props inside trails or house pads (`Trees/poles inside house radius(<30) = 0`).
  - **House-to-Detour Clearance & Exact Terrain Alignment:** `ApplyProceduralHouses` now validates house + trail clearance (`88` / `82` / `48` studs) against all roads/detours and warehouse exclusions, clears `IsCanyon` on house segments, and `buildHouses` samples a 5-point baked-Terrain footprint per house so every house sits flush (`bottomY - terrainY = -0.15`, `0` underground).
  - **Detour Dead-End Barricades & Strengthened Factory Exclusions:** Added concrete hazard barricades on terminal detour tips and expanded `Factory` exclusion margin (`+24` studs, `whFloorY - 6.0` voxel carve -> `maxY = -2.89`, `0` grass cells inside `Factory`).
- **Verification:** Verified via the live reloaded `_G.ParallaxMapCreator` (`v3.0`) `GenerateRandomMap` + `Confirm()` (`Workspace.AuthoredMaps` & `ServerStorage.AuthoredMaps` both populated), 6 `screen_capture` visual inspections (detour + straight road, roadside house, deep-forest house + trail, `EndWarehouse`, grass-free `Factory` interior, post-Confirm aerial overview), Play Solo (`0` game script errors, `98/98` preloaded assets), and saved `"Test"` (`v16`).

### 2026-12-25 — Game Porter v2.0: Full GUI & Script Fidelity Fixes + `"Test"` Repair (`v22`)
- **Fixed Broken GUIs in `GamePorterCore.lua` (`ParallaxGamePorter.rbxmx` `v2.0`):**
  - Added missing GUI properties to `CLASS_PROPS`: `ResampleMode`, `TileSize`, `ClipsDescendants`, `ImageRectOffset`, `ImageRectSize`, `BorderColor3`, `BorderMode`, `Active`, `AutomaticSize`, `Selectable`, `HoverImage`, `PressedImage`, `LineHeight`, `MaxVisibleGraphemes`, `TextTruncate`, `TextStrokeColor3` (on `TextButton`/`TextBox`), `MultiLine`, `TextEditable`, `Modal`, `ScrollBarImageTransparency`, `VerticalScrollBarInset`, `HorizontalScrollBarInset`, `VerticalScrollBarPosition`, `ElasticBehavior`, `ScrollingEnabled`, `TopImage`/`MidImage`/`BottomImage`, `ScreenInsets`, `ClipToDeviceSafeArea`, `SafeAreaCompatibility`, `Brightness`, `MaxDistance`, `ResetOnSpawn`, `SizeOffset`, `ExtentsOffset*`, `StudsOffsetWorldSpace`, `HorizontalFlex`, `VerticalFlex`, `ItemLineAlignment`, `FillDirectionMaxCells`, `StartCorner`, `BorderStrokePosition`, plus `UIFlexItem`, `UIPageLayout`, and `UITableLayout`.
  - Added deterministic `DEFERRED_PROP_ORDER` pass in `ImportTree` so `FontFace`/`TextScaled`, `ScaleType`/`TileSize`/`SliceCenter`, `ResampleMode`, `ClipsDescendants`, `CollisionGroup`, `RunContext`, and `Enabled` never clobber each other, plus a `Part` fallback if `UnionOperation`/`IntersectOperation`/`NegateOperation` fails `Instance.new` so child scripts/GUIs are never dropped.
- **Fixed Broken Scripts & Environment (`GamePorterCore.lua`):**
  - Upgraded `STATIC_MAP_SERVICE_SOURCE` with `StaticMapGraph` (`GetShiftStops`, `AssignShiftHauntedManors`, `FindNearestRoadCell`) discovering `DropoffPad`s in `Workspace.AuthoredMaps.*`, firing `OnDropoffPadSpawned`, `EndShiftWarehouse` depot resolution (`ReserveAndRelocateDepot`), and `Folder`-safe `IsPositionInFactory`.
  - Added `PhysicsService` collision groups (`VanBody`, `VanWheel`) + `StarterPlayer` (`LuaCharacterController = Legacy`, `CharacterUseJumpPower`, `AutoJumpEnabled`, camera settings) capture & `RestoreEnvironment` auto-restore, plus missing gameplay `CLASS_PROPS`/`REF_PROPS` (`Humanoid`, `Tool`, `Smoke`, `Fire`, `Sparkles`, `TrussPart`, `AnimationConstraint`, `IKControl`, `CylindricalConstraint`, `NoCollisionConstraint`, `RigidConstraint`, `LinearVelocity`, `AngularVelocity`, `VectorForce`, `Torque`, `SoundGroup`, `SelectionBox`, `BoxHandleAdornment`) and full non-excluded `ReplicatedStorage` capture.
- **Repaired & Verified `"Test"` (`placeId: 115499508557137`, `v22`):**
  - Repaired all `PixelGame_*` GUIs (`407` `Pixelated` images, `30` `TileSize` scanlines/headers, `72` `ClipsDescendants`), restored `VanBody`/`VanWheel` collision groups and `StarterPlayer` Legacy settings, updated `MapService` + `ShiftService.isPosInsideDepotBay` (`ShiftEndZone`), reloaded Studio (`_G.ParallaxGamePorter.VERSION == "v2.0"`), verified `PixelGame_ShiftHUD` round-trip (`0` errors, `ResampleMode = Pixelated`, `TileSize = {0, 4}, {0, 4}`), Play Solo (`0` game errors, `98/98` assets, `4` authored stops discovered, crisp Client HUD `screen_capture`), and saved `"Test"` (`v22`).

### 2026-12-25 — Game Porter v2.1 & Map Creator v3.1: Fix Skipped Sibling Parts, Lighting Port & Porch Pads (`Test` `v25`)
- **Fixed Skipped Repeated-Name Parts (`GamePorterCore.lua` `v2.1`, `ParallaxGamePorter.rbxmx`):**
  - Tracked `createdInThisCall` and `matchedPreExisting` inside `ImportTree` so newly created containers never treat repeated-name sibling parts (van ribs, hazard stripes, marker lights, factory walls, `StartArea` props) as duplicates—restoring `"Test"` to full source counts (`DeliveryVan`: `2968`, `Factory`: `591` vs `583`, `StartArea`: `2864` vs `1430`).
  - Updated `countNodePresence` in `GetItemStatus` to match repeated siblings 1-to-1.
- **Fixed Lighting Porting (`GamePorterCore.lua` `v2.1`):**
  - Fixed `CLASS_PROPS.Sky` property names (`SkyboxBk`..`SkyboxUp`, `SkyboxOrientation`), forced `OverwriteExisting = true` when importing `Lighting` items so Baseplate default `Sky`/`Atmosphere`/post-effects are cleanly replaced (`ForestNocturnalAtmosphere` `Density = 0.345`, `Sky`, `HorrorGrade`), and fixed `GetItemStatus` for `lighting_properties` by comparing `ClockTime` and `Brightness`.
- **Fixed Porch Monster & Delivery Pad Placement (`MapCreatorEngine.lua` `v3.1`, `ParallaxMapCreator.rbxmx`, `STATIC_MAP_SERVICE_SOURCE`):**
  - Updated `buildHouses()` in `MapCreatorEngine.lua` to place `DropoffPad`s using the exact `HorrorKit_Houses` template offset (`houseTmpl:GetPivot():ToObjectSpace(padTmpl.CFrame)`) right on the porch deck and record `HouseCenterPos` on each pad.
  - Updated `StaticMapGraph:GetShiftStops` in `MapService` to return `WorldPos = entry.HousePos` (distinct from `PadWorldPos`, `16.97` studs apart) so `PorchMonster._spawnAtPad` spawns behind the pad in the doorway.
- **Verification:** Recaptured `106` items from `"Endless"` (`93445054108906`), repaired `"Test"` (`115499508557137`), verified 4 `screen_capture` shots (`DeliveryVan` ribs/stripes/`13` intact, `Factory` side wall intact, `DropoffPad` on front porch deck, nocturnal highway lighting), Play Solo (`0` game errors, `98/98` assets, `stopsCount = 4`, `doorDist = 16.97`), and saved `"Test"` (`v25`).

## 2026-12-25 — Antigravity — Removed 3D Drop-Cage Contracts & Created 8 Monochrome Horror Pixel-Art Polaroids (`Test` v32)
- **3D Contract Removal (`Test` v32):**
  - Removed `ReplicatedStorage.Assets.ContractCages` (`ContractCageTemplate`, `CageTier_1..5`, `CageConnector`, `PolaroidCard`) and stripped 3D drop-cage, chain, Polaroid burn/rust, and `DeliveryVan.ContractCorkboard` logic from `ContractService`, `ContractController`, `TetherGrabService`, `TetherGrabController`, and `dropcontractsServer` (while preserving `ContractDefs`, active-contract multiplier/attribute state, `IntoTheFog` atmosphere, and Admin `Mothman` omen).
  - Verified in Play Solo with `0` game-script errors (`ContractCages = nil`, `ContractDropCages = nil`, `ContractCorkboard = nil`) and saved **`Test`** **Version 32**.
- **2D Horror Polaroid Pixel Art (`Pixel Art Studio`):**
  - Designed, visually inspected, and exported 8 custom `80×96` monochrome black-to-white (`#040404`–`#f2f2f2`) hollow horror Polaroids (not yet wired into Studio pending user review): `Polaroid_Back`, `Contract_ColossalGrounds`, `Contract_MidnightBrood`, `Contract_BlackoutHighway`, `Contract_IntoTheFog`, `Contract_Karnabo`, `Contract_CrawlieSwarm`, and `Contract_MothmanOmen`.

## 2026-12-25 — 2D Pixel-Art Polaroid Contract GUI Implemented (`Test`)
- **Uploaded 8 Custom Monochrome `128×156` Pixel-Art Polaroids** to Roblox (`Polaroid_Back` `135343505731647`, `Karnabo` `123339985215711` [Roblox-safe clothed], `IntoTheFog` `106521800450126`, `MothmanOmen` `92310189618935`, `CrawlieSwarm` `74402196194938`, `BlackoutHighway` `132234807972074`, `ColossalGrounds` `133244774605663`, `MidnightBrood` `82919050349221`) and wired into `ReplicatedStorage.Shared.ContractDefs`.
- **Server (`ContractService` & `dropcontractsServer`):** Implemented `StartRoundDraft`, `SelectContract`, `DenyContract`, `CloseDraft`, `ContractState` / `ContractFX` broadcasts, `Net.OnClientReady` sync, and auto-close when `ShiftPhase == "Active"`.
- **Client (`ContractController`):** Built `ContractPolaroidGui` (shown after boot screen) with tilted Polaroid fan drop-in from top, hover spin-around reveal + chin details + `[ACCEPT]`/`[DENY]` actions, green downward burn on Accept, red upward burn on Deny/AutoDeny/Skip, 2D pixel fire particles, and automatic `Modal = true` cursor unlock/cleanup. Verified in Play Solo with `0` script errors.
- **Upgraded 2D Polaroid Burn VFX (`ContractController`):** Replaced the single-line wipe with a 16-column staggered fire → charred black paper → delayed ash-withering effect (`FLAME_DURATION = 0.92s`, `WITHER_DELAY = 0.48s`, `WITHER_DURATION = 1.05s`) featuring dancing pixel flame tongues, glowing sear edges, soot scorch halos, charred black paper trailing behind the flames, and curling ash flakes peeling off the crumbling edges. Verified mid-burn in Play Solo with `0` contract script errors.
- **Rotation-Safe Burn Cropping (`ContractController`):** Replaced `ClipsDescendants` column clipping (which Roblox ignores on rotated `GuiObject`s) with per-column `ImageRectOffset`/`ImageRectSize` UV slicing (`512×624` native) plus synchronized `ChinOverlay`/`StampLabel`/`Shadow` fade & shrink so withered Polaroid regions disappear cleanly with zero ghosting. Verified in Play Solo (`0` contract script errors).
- **Fixed `ParallaxGamePorter` Plugin Open Crash:** Removed invalid `(parent :: any).__porterUsed` `Instance` property access in `countNodePresence()` inside `GamePorterCore` (`ParallaxGamePorter.rbxmx`), replacing it with a local `usedSet: { [Instance]: boolean }` table passed through `GetItemStatus()`, and wrapped `ensureUI()` in `xpcall` so the widget opens cleanly.
- **Ported 2D Polaroid Contract System to `Endless` (`placeId: 93445054108906`):** Removed `ReplicatedStorage.Assets.ContractCages` and legacy 3D tether cage hooks (`TetherGrabService`, `TetherGrabController`), and synced `ContractDefs`, `ContractService`, `ContractController` (with 16-column fire → char → delayed ash wither), and `dropcontractsServer`. Verified in Play Solo (`0` contract script errors) and saved.

## 2026-12-25 — Rally Turn Signal & Co-Op Front Passenger Pacenotes (`Tutorial`)
- **6 Uploaded Rally Turn-Arrow Icons:** Created and uploaded `Turn_1_SharpLeft` (`118380299716046`), `Turn_2_CurveLeft` (`91612795603764`), `Turn_3_SlightLeft` (`128910625550430`), `Turn_4_SlightRight` (`86058890443783`), `Turn_5_CurveRight` (`100238873920489`), and `Turn_6_SharpRight` (`137807968321208`).
- **Server (`TurnSignalService` + `NetDefs`):** Added `TurnSignalCall`, `TurnSignalShow`, and `RoadPathSync` remotes; extracts the universal road centerline from Endless `ProceduralRoadGraph` or Authored Map `RoadSegment_*` / `ForestRoadMap` and relays Front Passenger pacenote calls (`1–6`).
- **Client (`TurnSignalController`, `ShiftController`, `HotbarController`):**
  - **Solo (`#Players <= 1`):** Automatically detects upcoming turns (`Slight` / `Curve` / `Sharp` L/R) along the road path ahead and displays the top-center rally turn sign with distance readout and radio beep.
  - **Co-Op (`#Players >= 2`):** Disables auto-detection and gives the Front Passenger a `550M` Full-Path Mini-Tracker + `[1]–[6]` Pacenote Callout Bar (blocking Hotbar `1–4` while active) to signal the driver; also renders the full road path polyline on `TrackerScreen` in `ShiftController`.
- Verified both driver turn sign and Front Passenger pacenote UI in Play Solo (`0` script errors) and saved.

## 2026-12-25 — Map Creator Plugin v3.2 Fixes (`ParallaxMapCreator.rbxmx`)
- **Uncapped Hill Terrain & Grounded Roadbeds (`MapCreatorEngine.lua`):** Replaced the fixed `[-64, 64]` terrain voxel ceiling with dynamic `128`-stud vertical bands (`cy0..cy1`) keyed by `cx:cy:cz` for clean undo/cancel, tightened non-bridge roadbed fill (`nearestRoadY - 1.5`), widened `sampleGroundY` raycasts, and added a post-write `task.wait()` so tall hills never leave roads floating.
- **3D Sloped Curved Guardrails:** Replaced flat horizontal guardrail spawns with continuous slice-to-slice `Infra_Guardrail_Straight` segments oriented along the full 3D slope & curve chord (`CFrame.fromMatrix`), eliminating stair-stepping and gaps on sloped bends.
- **Bulletproof House Road-Clearance:** Added `IsHouseFootprintClear`, `ResolveHouseLateral`, and `TryPlaceHouse` testing all 9 rotated house bounding-box points against every road segment (`35` studs) and warehouse exclusion before placing either manual or procedural houses (default `ROADSIDE_HOUSE_LATERAL = 74`).
- **Working Dark-Zone Toggle & Purple Indicators (`MapCreatorPluginUI.lua` + `MapCreatorEngine.lua`):** Added `resolveSelectedSegment()`, clickable `SegHandle_*` midpoint gizmos, `< Prev Seg` / `Next Seg >` controls, Explorer selection sync, vivid purple dark-zone ribbons (`SegRibbon_*`), and green outer selection rails (`SegSelRail_*`).
- **Delivery vs. Scenic House Controls & Beacons:** Added manual `Role: DELIVERY HOUSE` vs. `SCENIC HOUSE` toggle, selected-house toggle/delete, procedural `Delivery Count` stepper (`0..20`) in `ApplyProceduralHouses` / `GenerateRandomMap`, and preview-only gold `DELIVERY #<N>` beacons + `BillboardGui` badges + pad markers (plus muted `SCENIC` badges), all stripped cleanly on Confirm.
- **Map Creator Plugin v3.3 Hotfix (`ParallaxMapCreator.rbxmx`):** Fixed **"Remove Selected House"** wiping/stalling large maps by switching it to `rebuildPreviewNow(false, false)` (skipping full terrain rebake), adding a `pcall` + `isRebuilding` re-entrancy guard in `MapCreatorPluginUI.lua`, running `BakePreviewTerrain` *before* clearing preview children in `RebuildPreview`, and culling `BakePreviewTerrain` chunks to nearby road/house/warehouse/terrain-mod features (`10×–50×` faster on large maps).

## 2026-12-25 — Sectional Map Loader & Horizon Fog Optimization (`Tutorial` + Plugins)
- **Sectional Spatial Map Loader (`MapService` in `Tutorial` + `ParallaxGamePorter.rbxmx`):**
  - Partitioned authored maps (`Workspace.AuthoredMaps`) at runtime into `240`-stud XZ spatial sections cached in `ServerStorage.__MapSectionsCache` (zero client replication when unloaded), streaming sections in/out (`LOAD_RADIUS = 440`, `UNLOAD_RADIUS = 580`, max `3` mounts/unmounts per `0.20s` step) around players, `DeliveryVan` (with velocity lookahead), and active monsters.
  - Pre-indexed full `StaticMapGraph:GetSpinePoints()`, sorted `DropoffPad`s, and `EndWarehouse` before partitioning so `TurnSignalService`, `ShiftService`, and `PorchMonster` keep working seamlessly; replaced `Workspace:GetDescendants()` scans in `GetDropoffPads` and `IsNearLightSource` with cached/tagged lookups.
  - Disabled `CastShadow` & `CanTouch` on flat ground road ribbons (`RoadDeck_*`, `CenterDash_*`, `EdgeStripe_*`, `Sidewalk_*`, `MudVerge_*`, `DetourApron*`) and `WorldFill` background props while preserving 100% of `Ultra` mesh detail, trees, and houses (`MapCreatorEngine.lua` bumped to `v3.4` in `ParallaxMapCreator.rbxmx`).
- **Horizon Fog & Streaming Calibration (`Tutorial`):**
  - Set `Workspace.StreamingTargetRadius = 512` (`MinRadius = 128`) and tuned `ForestNocturnalAtmosphere` (`Density = 0.455`, `Haze = 3.25`, `FogEnd = 340`) across Studio `Lighting`, `ForestAtmosphereController`, and `ContractController` so unloaded sections (`440+` studs) are completely hidden behind nocturnal fog.
- **Play Solo Verification:** Verified `10 / 31` sections loaded at spawn (`2,802` live parts vs. `14,970` total — `81%` reduction), dynamic ahead-loading (`10 -> 22` sections on van travel), `atmoDensity = 0.455`, and `0` game-script errors; saved `Tutorial` Version 23.
