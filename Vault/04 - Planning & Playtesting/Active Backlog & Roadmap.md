---
type: planning
status: planned
place: both
tags:
  - type/planning
  - status/planned
  - place/both
updated: 2026-12-05
---

# Active Backlog & Roadmap

Back to [[00 - Dashboard]] · Kanban View: [[Sprint Board]] · Related: [[UI Placeholders & AssetCatalog]] · [[Monsters Index]] · [[Playtest Log]]

---

## 1. Unscripted & Partial Monster Models Ready for AI
- [ ] **[[Thumper]] (`Monster13_Thumper`, 257 parts, 15 bones):** Design behavior & wire `ThumperMonster` + `ThumperController` + `BestiaryDefs` + Wrist Admin spawner.
- [ ] **[[TimberMaw]] (`Monster14_TimberMaw`, 242 parts, 18 bones):** Design colossal forest/roadside threat & wire `TimberMawMonster` + `TimberMawController`.
- [ ] **[[Mothman]] (`Monster15_Mothman`, 323 parts, 34 bones):** Expand beyond `MothmanOmen` / `IntoTheFog` contract cues if promoted to a full roaming/flight encounter.

---

## 2. Planned Gameplay & Warehouse Features
- [ ] **ChuteShop Bounty Board & Trophy Wall:** Daily bounties for specific monsters / BioSalvage parts and a physical display wall for rare harvested drops (see [[Van Build, Upgrades & Armory]]).
- [ ] **Clean up stale sections in `Horrorr-Game/GAME_DESIGN.md`:** Remove old "Not procedural yet" / early TODO notes and sync `FogEnd = 210` & `UltraTreelineCount = 0` (`v728`) back into `GAME_DESIGN.md`.

---

## 3. Open Pixel UI & Art Polish *(Synced from [[UI Placeholders & AssetCatalog]])*
- [ ] **12+ Unique 32×32 Dithered Pixel Monster Portraits** (`Page_Guide` & Lobby `Dossier`).
- [ ] **16×16 Pixel Calendar / Timecard Icon (`Icon_Calendar`)** for Lobby `DailyLogin`.
- [ ] **Consolidate secondary monster HUDs** (`ForestHunterHUD`, `StareMonsterHUD`, `PorchMonsterHUD`, `HitchhikerHUD`) into unified `StarterGui.PixelGame_MonsterAlerts`.
- [ ] **Main-Game `PromptUIController`:** Upgrade circular keybadge prompts to 16-bit square pixel keycap + pip hold bar matching Lobby.
- [ ] **Remaining procedural micro-fills:** Wrist PDA Admin rows (`CmdRow_Template`), Hotbar Slots 1–4 mini-bars, Flip Van cooldown sweep, Parcel crack overlays, Remote Van mini boost fill.
- [ ] **Run Card Draft Custom Emblems:** Replace temporary `AssetCatalog.Images.Icon_*` reuse on `StarterGui.PixelGame_CardDraft.CardsRow.Card_1..3.IconImg` with dedicated 16×16 / 24×24 pixel card emblems.

---

## 4. Explicitly Cut / Do NOT Add *(Creative Exclusions)*
- **NO** distant wildlife silhouettes in the woods.
- **NO** glowing ambient animal eyes in the treeline.
- **NO** perched or ambient wildlife crows.
- **NO** replacing the reverted procedural CRT `DeathScreenGui` or smooth calibrated Stamina/Boost/Fuel/HP/Chase/Mash gauges with chunky pixel pips.
- **NO** simplifying/downgrading detailed `Ultra` forest prefabs to chase low-end FPS (solve pop-in via streaming radius & far-fog spawn bands instead).
