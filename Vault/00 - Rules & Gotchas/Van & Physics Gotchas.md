---
type: rule
status: live
place: both
tags:
  - type/rule
  - status/live
  - place/both
  - system/van
updated: 2026-12-02
---

# Van & Physics Gotchas

Back to [[00 - Dashboard]] · Related: [[Two-Place Architecture]] · [[Camera & RenderPriority Stack]] · [[Van Build, Upgrades & Armory]]

---

## 1. Moving Van Physics Rule (NEVER Violate)
- **Never anchor parts attached to `Workspace.DeliveryVan`.**
- Any player-placed upgrades, cameras, monitor screens, armor, or decorative props must be **massless** and welded to the van's primary body using `WeldConstraint`s, stored as relative `CFrame` offsets (`vanRoot.CFrame:ToObjectSpace(...)`).
- **Update `VanDrive`'s `owner` table for new door/panel detail folders:** Anything not mapped in `VanDrive`'s `owner` table welds to the chassis and floats in place when doors swing open (learned from 96 `RearDoors.LeafDetailL/R` parts). Always test by rotating the door weld on Server and checking part drift.

## 2. Cargo Boxes (`DeliveryBox`) & Ownership
- Unanchored `"CargoBox"` packages (`Density = 0.01`, `Friction = 0.55`, `Elasticity = 0.02`) live in `workspace` (NOT parented inside `DeliveryVan`).
- **`InVan` box network ownership MUST match the active `DriverSeat` occupant** (resetting to auto when dropped), paired with lockstep door-aware `Heartbeat` containment (client when driving, server when parked) so boxes never jitter or tunnel through closed walls while still tumbling out open doors (`DroppedBox = true`).

## 3. Seating, Sliding & Seat-Switching (`VanDrive`, `VanController`, `VanAnimController`)
- **Disambiguate front passenger seat:** Always target `FrontPassengerSeat` (or check `rel.Z < -5 and rel.X > 0`), never bare `Seats.PassengerSeat` (which hits a rear cargo bench).
- **Never toggle `Seat.Disabled = true` while occupied or on the same frame as `Seat:Sit(hum)`:** Toggling `Disabled` breaks `SeatWeld` and ejects players. Keep `Seat.Disabled = false` while occupied and prevent walk-over sitting with `CanTouch = false`, `CanCollide = false`, non-collidable `CollisionGroup`, and stripping `TouchTransmitter`.
- **Set `ModelStreamingMode = Enum.ModelStreamingMode.Persistent`** on vehicles (`DeliveryVan`, `TrafficSedan`, Lobby `DepartureVan`) when `StreamingEnabled = true`.
- **Keep seat-transition welds (`SwitchSlideWeld`, `VanEnterWeld`, `VanExitWeld`) pure translation:** Never bake lift/pitch/roll into the physical `C0` (it pushes into the physics-owned chassis and hops the van ~1.3 studs). Draw cosmetic arc/tilt on the client instead.
- **Keep character parts `Massless = true` until HRP physically clears a chassis-local keep-out box** on exit (not just a fixed `0.2s` timer), or depenetration against the cab spins/flips the van.
- **Anchored Lobby seats (`DepartureVan`):** On exit, replicate `ExitCFrame` to Client (`char:PivotTo` over `Heartbeat` until `SeatPart == nil` and outside) plus a deferred server check, because returning network ownership overwrites same-frame server `CFrame` writes.
- **Seamless `[C]` seat switching without standing up:** `Seat:Sit(hum)` no-ops if `hum.Sit == true`, and bent R6 legs shift `SeatWeld.C1.Y` to `-0.76` instead of `-1.50` (0.74-stud camera drop). Set `hum.Sit = false` during `SwitchSlideWeld`, wait `~0.18s`, explicitly restore `newSw.C0` & `newSw.C1 = CFrame.new(0, -1.5, 0) * CFrame.Angles(-math.pi/2, 0, 0)`, keep `CameraSubject = hum`, and hold chassis-local look direction at `Camera + 1` for `0.4s` to stop Roblox's `VehicleCamera` yaw/pitch snap.
- **Cab posture & first-person limbs:** Seat torso back (`CAB_SEAT_SHIFT <= 0.2`), lean `Neck` forward `~0.45` studs **only on `char == localPlayer.Character`** (so remote players aren't hunchbacked), and force `LocalTransparencyModifier = 0` on `RenderStepped` in `LockFirstPerson` so hands/feet stay visible.
- **Exiting with `AvatarAbilities` / `ControllerManager`:** Edge-detect `Space`/`ButtonA` in `RenderStepped` (guarded against chat focus!) and fire server `LeaveSeat`.
- **Wait for `DeliveryVan.VanControl`** before binding `VanAnimController`, and flush the final rate-limited `"Pose"` packet on `Heartbeat`.
- **Clean up on `Humanoid.Died` / `CharacterRemoving`:** Always run `VanDrive.cleanupPlayerVanState` and disconnect `charConns` in `VanController` so dying mid-entry/seated never leaves stuck crouch poses or broken first-person locks.

## 4. 3rd-Person Chase Camera Safety (`VanController`, `v728`)
- **NEVER lerp `chaseCurrentPos` in world space** behind the moving van (causes 8–10 stud speed lag & FPS-dependent rubber-banding). Always lock X/Z to the van chassis with exponential smoothing (`1 - math.exp(-dt * rate)`) on `chaseYaw`, `chaseAnchorY`, `chaseSpeedPull`, and `chaseCurrentDist`.
- **Start occlusion raycasts above the van roof (`Y + 8.0`)** with `RespectCanCollide = true`, excluding `DeliveryVan`, `CurrentCamera`, all player characters, all tagged `DeliveryBox`es, `ClientForestAtmosphere`, and skipping transparent parts (`>= 0.55`) or thin poles (`minXZ < 2.8, Y < 36`).
- **Bind via `RunService:BindToRenderStep("VanChaseCameraStep", Enum.RenderPriority.Camera.Value + 2, ...)`**, never plain `RenderStepped:Connect`.

## 5. Van Cosmetics & Skins (Lobby & Main Game)
- Snapshot untouched vehicle `BasePart` colors/materials once at boot rather than filtering live HSV or resetting to `"FactoryWhite"`.
- Avoid loose substring checks like `"lock"` (which matches `"FrontBlock"` — use `"doorlock"`), and include `Cargo` alongside `Cab`/`RearDoors`/`SlidingDoor`.
