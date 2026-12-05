---
type: hub
status: live
place: both
tags:
  - type/hub
  - status/live
  - place/both
updated: 2026-12-04
---

# Graveyard Express — Master Vault Dashboard

> **P.A.R.A.L.L.A.X. Night-Shift Horror Delivery Game** (Roblox Universe `10777912870`)
> Shared GitHub Repo & Vault (`Zaliath/Horrorr-Game`, branch `main`, folder `Vault/`)
>
> **Teammate Setup (Obsidian):** Pull `Horrorr-Game` in GitHub Desktop → in Obsidian click **Open folder as vault** → select `Horrorr-Game/Vault`. Optional recommended free community plugins: **Dataview** *(keep JS Queries OFF)*, **Kanban** *(for [[Sprint Board]])*, and **Tasks**. Personal workspace tabs & plugin binaries are gitignored so teammates never get tab-merge conflicts.

---

## Live Roblox Places (Team Create)
| Place | Place ID | Role | Saved Version / Status |
| --- | --- | --- | --- |
<<<<<<< Updated upstream
| **The game part** | `93445054108906` | Main Game (Procedural highway, Delivery Van, 16 live monsters, 100% Blender PBR Haunted Manors & Contraband, ChuteShop, Armory, Contracts) | Active (`v798`) |
=======
| **The game part** | `93445054108906` | Main Game (Procedural highway, Delivery Van, 16 live monsters, 100% Blender PBR Haunted Manors & Contraband, ChuteShop, Armory, Contracts) | Active (`v799`) |
>>>>>>> Stashed changes
| **Graveyard Express** *(formerly `THE horror driving game`)* | `124598324996118` | Walkable Parking-Lot Lobby (Lot 04, Garage, Supply Cage, Emotes Lounge, 6-Bay Matchmaking) | Active |

---

## Vault Map

### 00 — Rules & Gotchas *(Read before touching any system!)*
- [[Van & Physics Gotchas]] — Moving van welds, seat transitions, `CargoBox` ownership, chase-cam roof raycast.
- [[UI & Template Rules]] — 16-bit CRT pixel reuse, `AssetCatalog`/`UITheme`, protected procedural/reverted HUDs.
- [[Streaming, Collision & Creative Rules]] — `StreamingMinRadius = 512`, `Atomic` models, foliage raycast safety, hard creative exclusions.
- [[Roblox Studio & MCP Quirks]] — Engine gotchas, `Loader` VM isolation, `DataService:GetAccountData`, group imports, git path.

### 01 — Architecture & Data Contracts
- [[Two-Place Architecture]] — Complete live inventory of Services (29 Main / 8 Lobby), Controllers (61 Main / 18 Lobby), and Shared modules (25 Main / 14 Lobby).
- [[Tags, Attributes & Remotes]] — Full `NetDefs` registry for both places, `CollectionService` tags, Attributes, and `CollisionGroup`s.
- [[Camera & RenderPriority Stack]] — Exact per-frame priority pipeline (`Camera - 8` → `Camera + 26`) so cameras & shakes never collide.
- [[Settings & Persistence]] — `Clockwork_Acc_v1` `ProfileStore` schema, `TeleportData`, and live Wrist PDA / Lobby settings.

### 02 — Art, Modeling & Assets
- [[Blender 5.3 to Roblox Pipeline]] — Scale (`1 stud = 0.28m`), 4-phase modeling, `~670 KB` FBX pack rule, Blender 5.3 roughness pack fix, rigging standards.
- [[VFX Engineering Bible]] — Inverted-normal 3D mesh VFX, concentric Vertex Paint shells, Cycles flipbook baking, `4×4` emitter tricks, and multi-phase timing.
- [[Visual Style, Palette & Scale]] — 16-bit CRT UI palette, matte horror forest palette, lighting/fog constants, and exact world measurements.
- [[UI Placeholders & AssetCatalog]] — 59 `AssetCatalog` assets, remaining custom pixel-art backlog, and intentionally procedural elements.
- [[Asset Folders & ID Ledger]] — All 17 GitHub `Assets/` directories plus verified `rbxassetid://` audio, texture, and model IDs.

### 03 — Content Bibles
- [[Monsters Index]] — Complete master table of **20 entities** (16 scripted live, 1 partial, 3 built models awaiting AI: [[Thumper]], [[TimberMaw]], [[Mothman]]).
- [[Mascots & Corporate Lore]] — [[Mascots & Corporate Lore#Pip|Pip]] (3-strike bunker defense & Shift 4 warning), [[Mascots & Corporate Lore#Parcel|Parcel]], and P.A.R.A.L.L.A.X. voice/PA tone.
- [[Van Build, Upgrades & Armory]] — 15 modular grid `VanModules`, 10 tiered upgrades, 8 Blender PBR weapons, 4 flashlight tiers, and 23 `ChuteShop` items.
- [[Haunted Manors & Contraband]] — 2 walk-inside 2-story Victorian manors (`Blackwood Estate`, `Ashvale Manor Lodge`), 4 Cursed Contraband artifacts, `35s` Curse Surge, `10m 40s+` shifts, `$750+` quotas & scaling `75s+` Corporate Audit sell-off.
- [[Contracts, Map & Weather]] — 6 Drop-Cage Polaroid contracts, 6 looping road formations, landmarks, `TrafficSedan`, `RainController`, and `ForestQuality` presets.
- [[Economy, Tax & Progression]] — Shift quotas, `TaxConfig` corporate tax & property fines, BioSalvage payouts, Monetization, Daily Login, Cosmetics, Promo Codes.

### 04 — Planning & Playtesting
- [[Sprint Board]] — Interactive **Kanban** board synced in plain Markdown (drag cards in Obsidian; Antigravity reads & updates directly).
- [[Active Backlog & Roadmap]] — Unscripted monster models, ChuteShop Bounty Board & Trophy Wall, open UI pixel art, and explicitly cut ideas.
- [[Playtest Log]] — Chronological feedback, clips, root causes, and verified fixes so good changes never regress.

### 99 — Templates
- [[Template - New Monster]] | [[Template - New Feature or System]] | [[Template - Playtest Note]]

---

## Live Vault Dashboards *(Auto-Synced via Dataview & Tasks)*

### Unscripted, Partial & Planned Items
```dataview
TABLE type AS "Type", status AS "Status", place AS "Place", updated AS "Updated"
FROM ""
WHERE (status = "unscripted" OR status = "partial" OR status = "planned")
  AND !contains(file.path, "99 - Templates")
SORT status ASC, type ASC, file.name ASC
```

### Open Vault Checklists *(Excludes Templates & [[Sprint Board]])*
```tasks
not done
path does not include 99 - Templates
path does not include Sprint Board
group by filename
limit 25
```

### Recently Updated Notes
```dataview
TABLE type AS "Type", status AS "Status", place AS "Place", updated AS "Updated"
FROM ""
WHERE file.name != "00 - Dashboard"
  AND !contains(file.path, "99 - Templates")
SORT updated DESC, file.mtime DESC
LIMIT 10
```
