---
type: content
status: live
place: both
tags:
  - type/content
  - status/live
  - place/both
  - system/mascots
updated: 2026-12-06
---

# Mascots & Corporate Lore (`P.A.R.A.L.L.A.X.`)

Back to [[00 - Dashboard]] · Related: [[P.A.R.A.L.L.A.X. Universe Bible]] · [[SpireStalker]] · [[Economy, Tax & Progression]] · [[UI & Template Rules]]

---

## Corporate Tone — `P.A.R.A.L.L.A.X.` Night-Shift Delivery Logistics
- **Shared 4-Game Canon ([[P.A.R.A.L.L.A.X. Universe Bible]]):** *Graveyard Express* is Division 04 of the 4-game P.A.R.A.L.L.A.X. universe (*Graveyard Express*, *Elevator to Floor 0*, *SUBMERGED*, *Gravity Reload*). Acronym canon is 3-tiered: officially `[REDACTED]` publicly (with an `SA-98` fine for asking), *Paranormal Anomaly Research, Acquisition, Logistics & Liability Administration X* in fine-print Easter eggs, and *Predictive Anomaly Recovery & Automated Logistics Laboratory for Applied eXperiments* in internal reality.
- Dystopian retro-terminal corporate bureaucracy masking lethal nocturnal anomalies.
- Terminal branding: `GRAVEYARD EXPRESS // UNIT 13`, `PARALLAX_WRIST_OS v4.2`, `SA-98 CORPORATE TAX AUDIT`, `P.A.R.A.L.L.A.X. FISCAL TERMINAL`, `ROUTE 09 — SHIFT EXIT`.
- Interactive boot screen across both places: `ReplicatedFirst.ParallaxBootScreen`.

---

## Pip *(Main Game Factory Mascot)*
- **Studio Path:** `Workspace.Factory.PipMascot` + `PipBoxBunker` (`FactoryMascotController`, `CombatService`, `DeathService`, `AudioController`).
- **Visuals:** Custom Blender 5.3 corporate CRT mascot with pure GUI-vector faces (`PipJoy`, `PipStarry`, `PipHappy`, shocked/warning expressions), `[E]` petting (`3.5s` anti-spam cooldown), voice chirps, and reactive run/shop commentary.
- **Shift 4+ Story Hook:** On Shift 4 Prep, Pip automatically warns the crew across the warehouse that the tall pale-faced spider from Shift 3 ([[SpireStalker]]) is no longer just watching — it is now hunting.
- **Invincible Shared 3-Strike Anti-Shooting Defense:**
  1. **Strike 1:** Harmless pastel-pink spark ricochet + shocked recoil warning.
  2. **Strike 2:** Pip dives into `PipBoxBunker` (outer-hinged cardboard flaps open → Pip hops in → flaps shut → armored steel hatch clamps down for `15.5s`), adds a **`+2.5%` Mascot Vandalism Tax Fine**, triggers a pulsing crimson 3-layer alarm ducking/warping factory music, and broadcasts a glitching P.A.R.A.L.L.A.X. AI PA warning.
  3. **Strike 3+ (Shared Across Crew, Kills Shooter Only):** Shooting Pip or her sealed bunker reflects a pastel-pink neon beam straight back, instantly killing the shooter (`CauseId = "PipRicochet"`) and hijacking `[TAB 03]` on their death screen into pastel-pink **`[TAB 03] // PIP_DOSSIER.EXE ^ ^`** with a happy mini Pip TV and teasing quotes.
- **Raycast Gotcha:** `CombatService` & `FactoryMascotController` must sync `CanQuery = visible` on `Bunker_SteelHatch`, `Bunker_FlapL`, `Bunker_FlapR`, and `PipMascot` so hidden bunker parts never ghost-block bullets.
- **PA Voice (`AudioTextToSpeech`) Recipe:** Keep `tts.Volume ~ 1.0`, single master `AudioFader <= 0.75`, neutral/crisp AI register (`VoiceId = "2"`, `Pitch ~ 0.2`, bandpass + subtle `+3.8%` metallic shimmer) — never stack faders > `1.5` or drop pitch to `-2.4`.

---

## Parcel *(Lobby Hub Mascot)*
- **Studio Path:** `Workspace.ParcelMascot` (`LobbyMascotController`) in **Graveyard Express (`124598324996118`)**.
- Custom Blender 5.3 companion mascot greeting couriers in Lot 04 with GUI-vector CRT expressions, `[E]` petting, and voice chirps.
