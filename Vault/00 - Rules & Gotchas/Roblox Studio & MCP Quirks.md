---
type: rule
status: live
place: both
tags:
  - type/rule
  - status/live
  - place/both
  - system/workflow
updated: 2026-12-12
---

# Roblox Studio, Luau & MCP Quirks

Back to [[00 - Dashboard]] · Source: `Horrorr-Game/LESSONS.md`, `GEMINI.md`, `CLAUDE.md`

---

## 1. Luau & Engine Gotchas
- **NEVER use `CFrame.Angles(±pitch, 0, 0)` for sloped stairs, ramps, handrails, wires, or diagonal beams — ALWAYS use `CFrame.lookAt`:** In Roblox's right-handed coordinate system, `+Z` is **Back** and `-Z` is **Forward**, so positive X-pitch (`CFrame.Angles(+pitch, 0, 0)`) lifts the `-Z` end UP and drops the `+Z` end DOWN (the exact opposite of ascending `+Z`, which flips stair soffits & handrails into an X across the stairs!). Always place sloped/diagonal spans endpoint-to-endpoint:
  ```lua
  local delta = pEnd - pStart
  part.Size = Vector3.new(width, thickness, delta.Magnitude)
  part.CFrame = CFrame.lookAt((pStart + pEnd) * 0.5, pEnd)
  ```
  Verify `part.CFrame.LookVector` points toward the ascending end (`LookVector.Y > 0`), and remember upright `PartType.Cylinder` length is always local **X** (`Size = Vector3.new(height, diameter, diameter)` + `CFrame.Angles(0, 0, math.rad(90))`).
- **Stair Soffit Coverage & Zero Coplanar Z-Fighting:**
  - For rectangular stair steps (rise `r`, tread `t`, pitch `θ = atan2(r, t)`), the bottom-back step corner line sits a full rise `r` below the inner-nook line (perpendicular thickness `r * cos(θ)`). Always size the sloped concrete soffit to `thickness >= r * cos(θ) + 0.16`, positioned so its top sits `~0.06` below the inner nooks and its underside clears every step's bottom-back corner by `>= 0.15` studs (`soffitCF:PointToObjectSpace(stepBottomCorner).Y > -soffitThickness * 0.5 + 0.02`).
  - Never give intersecting/adjacent stair parts identical coplanar side faces (`stepWidth == soffitWidth`) or longitudinal overlap (`Size.Z = tread + 0.03`). Inset step width by `0.04` (`width - 0.04`), keep `Size.Z = exact tread`, and offset overlapping floor/ceiling/wall slabs by `>= 0.01` studs.
- **NEVER use raw `CFrame.fromMatrix` for angled walls — use `CFrame.lookAt(mid, end)`:** Passing `back = -dir` with arbitrary `right` to `CFrame.fromMatrix` can produce a left-handed reflection or 90°-swapped basis, rotating every wall sideways. Always construct wall frames with `cf = CFrame.lookAt(mid, end)` and offset trims inward using `s = if cf.RightVector:Dot(inwardN) >= 0 then 1 else -1`. Also remember `CFrame.Angles(0, +yaw, 0) * Vector3.new(0, 0, +1)` = `(+sin(yaw), 0, +cos(yaw))` (so `+Z` Left branch = `-yaw`, Right branch = `+yaw`).
- **`Enum.BulkMoveMode.NoEvent` does NOT exist** — always use `Enum.BulkMoveMode.FireCFrameChanged`.
- **`Enum.Material.CorrugatedMetal` does NOT exist** — use `Enum.Material.Metal` or `Enum.Material.DiamondPlate`.
- **No parenthesized tuple returns inside inline `if/else`:** `else (0, 0, 0)` fails Luau compile; use full `if ... then ... else ... end` statements.
- **Avoid deprecated `rbxasset://sounds/swoosh.wav`:** Throws `Asset is not approved for the requester`. Use `rbxasset://sounds/action_falling.mp3`, `action_footsteps_plastic.mp3`, or `action_jump_land.mp3`.
- **Preloading assets (`AssetPreloadController` / `AudioController`):**
  - Pass actual `Instance`s (`ImageLabel` / `Animation`), **not** raw `"rbxassetid://"` strings, to `ContentProvider:PreloadAsync` (raw strings fail 63/64!).
  - Gate `HoverImage`/`PressedImage` reads on `IsA("ImageButton")`.
  - Run `PreloadAsync` inside `task.spawn`, never synchronously in `:Start()` or `execute_luau`, and keep preloaded `Sound`s pooled under `SoundService` (don't destroy temporary sounds).
- **Character knockback on client-owned avatars:** Writing `hrp.AssemblyLinearVelocity` from Server yields `0` on Client. Replicate a `Vector3` attribute, call `AntiExploitService:ExemptMovement`, set `hum:ChangeState(Freefall)`, and apply velocity on the Client.
- **Continuous aim/pose remotes vs discrete remotes:** Never put periodic aim packets (`FlashlightAim`, `LobbyFlashlightAim`) on the same remote as discrete actions (`PlayerAction`, `LobbyPlayerAction`), or `AntiExploitService` `MinInterval` drops real inputs.
- **R6 Motor6D fallback tips:** Standard R6 avatars lack `LeftGripAttachment`; always include fallback tip offsets `(0, -1.5, 0)` arms / `(0, -2, 0)` legs.
- **Resolve `StarterPlayerScripts` via `script.Parent`** in `ClientBootstrap`, never `StarterPlayer:WaitForChild("StarterPlayerScripts")`.
- **Neutralizing Studio `AvatarAbilities` (`LegacyCharacterFix`):** Keep `LuaCharacterController = Legacy`, destroy `ControllerManager` & `ControlState` (`EvaluateStateMachine = true`), and **disable scripts inside `AbilityManagerActor` + ensure an empty `"Abilities"` folder** rather than destroying `AbilityManagerActor` (destroying it triggers a 5s `PlayerModule` infinite-yield warning).

## 2. DataStore, Remotes & Teleports
- **Account Profiles (`DataService`):** Always use `DataService:GetAccountData` + `OnAccountLoaded` — **never** `GetProfile`, `IsLoaded`, or `OnSlotLoaded` (`slotProfiles` is unused!).
- **Flush before teleport:** Call `DataService:FlushPlayer` (`accProf:Save()`) before `TeleportService:TeleportAsync`, and use `TeleportAsync(placeId, players, options)` with `options.ReservedServerId = HttpService:GenerateGUID(false)` (never deprecated `ReserveServer` + `TeleportToPrivateServer`).
- **`AntiCheat` renames `DevRemote` at runtime:** Inspect remotes in Edit mode — random Play-mode remote names like `VYUCVTYJIDVADSUTPCV` are `AntiCheat` working as intended.
- **Exempt new movement in `AntiExploitService`:** Van boost (`140–158` > `120` cap), server `WalkSpeed`, knockbacks, and `AdminFly` must be exempted.

## 3. Roblox Studio MCP & Testing Rules
- **Check `get_studio_state` / `list_roblox_studios` before running `execute_luau`:** `Edit` fails in Play mode; `Server`/`Client` fail in Edit mode.
- **Never put unbounded yields (`WaitForChild()`, `CharacterAdded:Wait()`) in `execute_luau`**, and don't queue slow calls in parallel with `get_console_output`.
- **Isolated VM inside `execute_luau`:** `require(Loader)` returns an isolated copy (`Module '...' is not registered`), and `require(CmdrClient)` hangs! Verify live state via attributes, `Workspace` objects, `leaderstats`, or `ReplicatedStorage.CmdrClient.CmdrFunction:InvokeServer(...)`.
- **`multi_edit` pattern trap:** Never pass `replace_all: true` when `old_string` contains Luau pattern chars `( ) . + - * ? [ %` — it uses unescaped `string.gsub` and silently does nothing. Always use `replace_all: false` with unique context lines.
- **Long-string trap:** Never put `]]` inside `[[ ... ]]` in `execute_luau` — use `[=[ ... ]=]`.
- **Edit-mode `ModuleScript` cache:** Modifying `.Source` does NOT invalidate an already-`require()`d module in Edit VM; destroy & recreate the `ModuleScript` if you must re-`require()` it in Edit mode.
- **Group-place asset uploads & negative GPU cache:**
  - `Roblox_Studio.upload_image` uploads under personal account (can 403 in group places until authorized). Use Studio **File → Import 3D (`Ctrl+M`)** or Creator Dashboard under Group `382676491`.
  - After granting asset permissions, **reopen Roblox Studio** to flush negative `403` GPU texture caches!
- **Pre-shift Lobby boundary in Play Solo:** Before Shift #1 starts, `ShiftService` snaps players outside the factory back to `(-41, 5, 298)` — either start the shift, destroy `ShiftGateBarrier`, or anchor HRP briefly when taking outdoor highway QA captures.

## 4. Git & Team Workflow (`Horrorr-Game`)
- **Repo path:** `C:\Users\justh\OneDrive\Documents\GitHub\Horrorr-Game` (always verify `.git` exists — don't mistake untracked `Documents\P.A.R.A.L.L.A.X`!).
- **Windows Git binary:** `"$env:LOCALAPPDATA\GitHubDesktop\app-3.7.0\resources\app\git\cmd\git.exe"` (version folder may update with GitHub Desktop).
- **Always set `$env:GIT_TERMINAL_PROMPT = '0'` and `$env:GIT_EDITOR = 'true'`** so pushes never hang on interactive prompts.
- **NEVER run `git add .` blindly:** Leave untracked large local files (`Assets/audio/*.wav`, `Assets/blender/`) unstaged unless explicitly requested.
- **`DEVLOG.md` is strictly chronological (oldest top, newest bottom):** ALWAYS append new entries to the **BOTTOM**, never prepend at the top.
- **Keep `GEMINI.md`, `CLAUDE.md`, and `README.md` synced** if team-wide rules change (keep `GEMINI.md` team-neutral on developer names). Remind the user to commit Studio **Drafts** when Team Create collaborative editing is active.
