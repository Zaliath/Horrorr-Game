---
type: architecture
status: live
place: main
tags:
  - type/architecture
  - status/live
  - place/main
  - system/camera
updated: 2026-12-04
---

# Camera & RenderPriority Stack

Back to [[00 - Dashboard]] · Related: [[Van & Physics Gotchas]] · [[Two-Place Architecture]]

All camera modifiers follow a strict **Strip-Before-CameraModule → Apply-After-CameraModule** architecture so mouse aim never drifts and controllers never fight each other.

## Forced First-Person Standard (`The game part`, `v775`)
- **Main Game Default:** `StarterPlayer.CameraMode = Enum.CameraMode.LockFirstPerson` (`CameraMinZoomDistance = 0.5`, `CameraMaxZoomDistance = 0.5`). *(Lobby `"Graveyard Express"` remains 3rd-person for Emotes/Cosmetics.)*
- **3rd-Person Exceptions (Temporary Only):**
  - **Van `[V]` Chase Cam (`VanController`):** Temporarily switches to `Classic` + `Scriptable` while `[V]` is active in a van seat, and immediately restores `LockFirstPerson` (`0.5/0.5`) when toggling `[V]` off or exiting the van.
  - **Death Screen & Colossal Chaser Cinematic Grab (`DeathScreenController`, `ChaseMonsterController`):** Temporarily uses `Classic` (unlocking cursor for Death Screen / cinematic throw view) and always restores `LockFirstPerson` (`0.5/0.5`) on close/respawn.
  - **`DoorMonsterController` & `WristMenuController`:** Always restore `LockFirstPerson` (`0.5/0.5`) on foot (preserving `[V]` chase cam when closing Wrist PDA inside the van).
- **Modal Cursor Hygiene & `[N]` Cursor Unlock (`v775` / `v790`):** Every closed-by-default modal (`PixelGame_VanUpgrades`, `PixelGame_PersonalUpgrades`, `PixelGame_Armory`, `PixelGame_WristPDA`, `PixelGame_QuotaModal`, `PaystubModal`, `SalvageChest`, `Emotes`, `BagTray [4]`) uses `Modal = true` so the cursor unlocks ONLY while open; active on-foot HUDs (`CarriedCorpseHUD`, Hotbar Slots `1–4`) MUST keep `Modal = false` so mouse-look stays locked. Pressing **`[N]`** (`FreeCursorUnlocked` / `CursorUnlockModal`) toggles free cursor unlock while staying in First Person; `AtmosphereCameraController` also hides local `CastShadow` in First Person (`< 2.2` studs) so headlights/spotlights don't cast an oversized local shadow (`v790`). Top-bar Prep actions support `[Y]` (Start/Ready Shift) and `[U]` (Quota Terminal).

---

## Exact Frame Execution Order (`Enum.RenderPriority`)

| Priority Value | Step Name | Owner Controller | Purpose |
| --- | --- | --- | --- |
| `Camera - 8` (`192`) | `HorrorAtmosphereCamPre` | `AtmosphereCameraController` | Strips previous frame's `appliedCamOffsetCF` and `appliedFovDelta` before Roblox's `CameraModule` reads `cam.CFrame`. |
| `Camera - 6` (`194`) | `VanDamageShakePre` | `VanController` | Strips previous frame's `lastDmgShakeCF`. |
| `Camera - 5` (`195`) | Monster Shake Pre Steps | `WindowMonsterController`, `ChaseMonsterController`, `DoorMonsterController`, `ForestHunterController`, `GremlinMonsterController`, `StareMonsterController`, `CargoMonsterController`, `PorchMonsterController`, `PhantomSemiController`, `FogMonsterController`, `HitchhikerController` | Each strips its own `lastAppliedShakeCF:Inverse()` cleanly before `CameraModule`. |
| `Camera` (`200`) | Built-in `CameraModule` | Roblox Core | Samples mouse/gamepad input and updates `Custom` / `LockFirstPerson` camera. *(No-ops when `CameraType == Scriptable`.)* |
| `Camera + 1` (`201`) | `VanSwitchLookKeep` | `VanController` | Re-applies chassis-local look vector for `0.4s` after `[C]` seat switches so Roblox's `VehicleCamera` cannot snap yaw/pitch to `0/-18°`. |
| `Camera + 2` (`202`) | `VanChaseCameraStep` / `VanRemoteChaseCameraStep` | `VanController` | Drives 3rd-person `[V]` chase cam (`Scriptable`, van-locked X/Z, roof-origin occlusion ray, exponential smoothing, smooth speed/boost FOV) and 1st-person lean-out-window look-back. |
| `Camera + 8` (`208`) | `HorrorAtmosphereCamPost` | `AtmosphereCameraController` | Applies handheld walk/sprint head-bob, idle breath, strafe/corner roll (`<= 1.8°`), collision jolt, combat recoil, `+8°` wide-angle fisheye FOV push (ramps to `0` during ADS, `SettingFisheye`), and updates 24 FPS VHS static snow + baked `EditableImage` barrel-curved fisheye vignette/scanline rim *(returns early when `CameraType == Scriptable`)*. |
| `Camera + 25` (`225`) | Monster Shake Post Steps | Monster Controllers | Additive monster impact/roar/lunge shakes (`cam.CFrame = cam.CFrame * shakeCF`). |
| `Camera + 26` (`226`) | `VanDamageShakePost` | `VanController` | Additive van hull damage impact shake. |

---

## Rules for Adding Any New Camera Effect
1. **NEVER apply additive camera offset/shake without a matching `Camera - N` pre-step that multiplies by `lastOffset:Inverse()`** — otherwise `CameraModule` feeds the shake back into mouse rotation every frame (cumulative aim drift).
2. **NEVER drive a `Scriptable` camera via plain `RunService.RenderStepped:Connect`** — it executes *after* `Camera + 26`, fighting damage & monster shakes. Always use `BindToRenderStep` at `Camera + 2`.
3. **Always clamp `dt = math.min(rawDt, 0.05)`** and use exponential damping `1 - math.exp(-dt * rate)` so FPS dips never cause camera snaps.
4. **Always respect `SettingCameraShake`, `SettingViewBobbing`, `SettingFOV`, and `SettingFisheye`** attributes on `LocalPlayer`.
