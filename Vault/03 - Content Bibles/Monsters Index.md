---
type: content
status: live
place: main
tags:
  - type/content
  - type/monster
  - status/live
  - place/main
updated: 2026-12-02
---

# Monsters Index (20 Entities)

Back to [[00 - Dashboard]] · Related: [[Asset Folders & ID Ledger]] · [[Van Build, Upgrades & Armory]] · [[Contracts, Map & Weather]]

> Every monster forces a distinct counterplay action. Monster toughness scales on late shifts: `1 + (shift - 1) * 0.22 + DoubleDownTier * 0.25`.

---

## Live Scripted Monsters (16 Active AI Modules)
| Monster | Studio Model (`ReplicatedStorage.Assets.Monsters`) | Trigger / Habitat | Killable? | Primary Counterplay |
| --- | --- | --- | --- | --- |
| [[WindowMonster]] | `Monster2_Window` (110 parts) | Left / Right van cab windows | Repellable | Window cover (`[Z]`/`[X]` passenger) or cross-body haymakers (`[LMB]`) |
| [[StareMonster]] | `Monster3_Stare` (122 parts) | Rear van cargo bay | No | Look back / rearview mirror / CCTV `CH1`/`CH3`/`CH0` / flashlight gaze (`4.0s`) |
| [[GremlinMonster]] | `Monster4_Gremlin` (81 parts) | Drops on `Cab.Hood` (`>= 16` studs/s) | Repellable | Hard brake or violent steering swerves to fling off before windshield breach |
| [[Colossal Chaser]] | `Monster6_Skinwalker` (154 parts) | Stall (`22s`), slow (`70s` / `<= 35s`), incomplete Return, Hitchhiker crash | **No** *(eye flinch only)* | Boost `[Q]`, Horn `[H]`, Sniper/Flintlock eye-shot (`1.45s` flinch) |
| [[CargoMonster]] | `Monster5_Cargo` (113 parts) | Rear doors (`Rattling`) → cargo bay (`Wrecking`) | Repellable / Combat | Horn `[H]` / Boost `[Q]` early; `[E]` tackle + haymakers + Spartan kick; Crowbar/Shotgun |
| [[Skinwalker]] | `Monster6_Skinwalker` | Bait motionless in road (variant / Chaser rig) | Varies | Do not hit; swerve cleanly |
| [[ForestHunter]] | `Monster7_ForestHunter` (108 parts) | On-foot deep forest (`> 180` studs from road & van) | Retreats | Glowing-eye weakpt shots (`0.25×` body), Bear Trap (`4.6s`), return to road/van |
| [[DoorRipper]] | `Monster3_DoorRipper` (121 parts) | Driver-side running board (`>= 24` studs/s) | Repellable | Mash `[E]`/`[X]` to punch/kick & slam door shut |
| [[PorchLurker]] | `Monster9_PorchLurker` (107 parts) | Delivery house doorway (`55%` on `DropoffPad`) | Yes / Repel | Flashlight `[F]` for `1.2s`, Road Flare, Shotgun, or toss box from `> 11` studs |
| [[PhantomSemi]] | `Monster10_PhantomBus/Semi/Van` (220–252 parts) | Down highway lane from `260` studs ahead | **No** | Hold lane + Horn `[H]` or flash headlights `[L]` (vaults over van!) |
| [[Fogwardens]] | `Monster1_FogWardens` (290 parts) | Trailing `BackFogBarrier` | **No** | Flashlight `[F]`, Road Flare, or Horn `[H]` (`4.5s` scatter) |
| [[Hitchhiker]] | `Monster11_Hitchhiker_Middle/Shoulder` (27 / 101 parts) | Fast highway driving (`>= 38` studs/s) | Hazard / Friendly | Swerve around `Middle` (`75%`); slow `< 12` studs/s for `Shoulder` (`25%`, `+$150` tip!) |
| [[CreepyCrawlies]] | `CreepyCrawlie` (1 part) | Swarms, gunshots, `CrawlieSwarm` contract | Yes | Stomp, Crowbar, Shotgun, Bear Trap, Road Flare; mash QTE if grabbed |
| [[SpireStalker]] | `SpireStalker` (skinned FBX, `3.2×`) | Shift 3 Spook → Shift 4+ Hunt in treeline | **No** *(shooting enrages!)* | Avoid light/shots/proximity (`<= 44` studs); mash `[E]` × 15 if dragged |
| [[Karnabo]] | `Monster16_Karnabo` (228 parts, 19 `Motor6D`) | Roadside pedestrian (`Karnabo` contract) | Yes (`$165` + BioSalvage) | Leave neutral OR headshot crit with Sniper/Flintlock/Rifle |
| [[Wulver]] | `Monster12_Wulver` (154 parts) | `1-in-10` shifts along procedural forest river | **Passive Ally** | 95-stud safe **Sanctuary** blocking ForestHunter, Crawlies & Fogwardens! |
| [[ProgenitorCrawlie]] | `Monster17_ProgenitorCrawlie` (6 parts) | `BackFogBarrier` & `Contract_MidnightBrood` | Yes *(armor stripped by light)* | Tier 1–2 Flashlight / Headlights sear (`1.35×`); Tier 3 UV / Flare blinds (`1.65×`) |

---

## Built Models — Partial / Unscripted (`#status/unscripted` / `#status/partial`)
| Monster | Studio Model | Status | Notes |
| --- | --- | --- | --- |
| [[Mothman]] | `Monster15_Mothman` (323 parts, 34 bones) | `partial` | Perched `MothmanOmen` & `IntoTheFog` contract cues; full roaming/flight AI can still be expanded. |
| [[Thumper]] | `Monster13_Thumper` (257 parts, 15 bones) | `unscripted` | Rigged model saved in Studio; server AI & client controller not yet built. |
| [[TimberMaw]] | `Monster14_TimberMaw` (242 parts, 18 bones) | `unscripted` | Colossal rigged model saved in Studio; server AI & client controller not yet built. |

---

## Live Monster Status Tracker *(Auto-Synced via Dataview)*
```dataview
TABLE status AS "Status", killable AS "Killable", model AS "Studio Model", updated AS "Updated"
FROM "03 - Content Bibles/Monsters"
SORT status DESC, file.name ASC
```
