---
type: content
status: live
place: both
tags:
  - type/content
  - status/live
  - place/both
  - system/economy
updated: 2026-12-05
---

# Economy, Tax, BioSalvage & Progression

Back to [[00 - Dashboard]] · Related: [[Settings & Persistence]] · [[Van Build, Upgrades & Armory]] · [[Contracts, Map & Weather]]

---

## 1. Shift Loop, Extended Timers, Raised Quotas & Corporate Audit (`ShiftService`, `v783`)
- **Extended Shift Timer (`8–10+` min):** `420 + #stops * 40 + hauntedManors * 50` (Shift #1 = `640s` / **`10m 40s`**), giving crews time to deliver parcels AND raid walk-inside [[Haunted Manors & Contraband]]. Pre-departure road-timer hold (`hasVanDepartedDepot`) and paused Prep fuel drain remain active.
- **Raised Quotas (Mandating Contraband Hauls):** Shift 1 = **`$750`**, Shift 2 = `$950`, Shift 3 = `$1,150`, Shift 4 = `$1,550`, Shift 7 = `$2,350` × Double-Down multiplier. Starter accounts still receive `150 CR` stipend + one-time `+$150 CR` `FirstShift` lobby credit bonus.
- **Scaling Corporate Audit Sell-Off Countdown (Purge Redesign):** Returning to Depot short of Quota starts a **`75s` base + `15s` per extra Haunted Manor above 2** (`75s` Shifts 1–3, `90s` Shifts 4–6, `105s` Shifts 7–9, `120s` Shifts 10+) Corporate Audit countdown (pauses depot loiter purge, locks `ToggleReady`, pulses depot red, displays 16-bit CRT `CorporateAuditBanner`). Selling [[Haunted Manors & Contraband|Cursed Contraband]] or Bio-Salvage on `ChuteShop`'s `SELL LOOT / BIO` pad credits **both Team Cash AND Shift Quota** via `ShiftService:AddQuotaRevenue` — reaching Quota immediately cancels Corporate Audit & unlocks the Quota Terminal; hitting `0s` still short fires `triggerQuotaDefaultLiquidation`.
- **Quota Cycle:** 4-shift quota window (`QuotaExtractionBoard` in `StartArea`) with scaling `PayoutMultiplier`, `StreakJackpot` (`0%` tax), and **Extract vs Double Down** decision when quota clears (`DoubleDownTier` boosts both payout and monster toughness `+0.25/tier`).
- **Payouts & Bonuses:**
  - Standard delivery stop: `+$100–$120` + on-time shift bonus (forfeited if stop is missed or timer hits `0:00`).
  - **Cursed Contraband (`ContrabandService`):** `$240` (`Cursed Mantle Clock`), `$285` (`Haunted Static Radio`), `$340` (`Unstable Bio-Vial`, `-25%` if cracked), `$460` (`Heavy Corporate Safe`) — sold on `ChuteShop` `SELL` pad for Team Cash + Quota + `20%` Personal Cash cut.
  - [[Hitchhiker]] (Shoulder variant): `+$150` tip at next delivery stop.
  - [[Contracts, Map & Weather|Polaroid Contracts]]: `+35%` to `+65%` payout / `+25%` to `+50%` salvage bonuses.
  - Roadside `SalvageChest`s: Free Credits & Jerrycans; indoor manor supplies: `AA Batteries`, `Rad-Cola`, `Canned Rations`, `Stashed Cash`.
  - **BioSalvage (`BioSalvageService` / `BioSalvageDefs`):** Sell monster corpses & Specimen Pouch parts (`Part_SeveredClaw`, `Part_JaggedFang`, `Part_OcularGlobe`, `Part_ChitinCarapace`, `Part_WendigoAntler`) in `ChuteShop` `SELL` mode (also counts toward Shift Quota & Audit via `AddQuotaRevenue`!).

---

## 2. Corporate Tax & Property Damage Fines (`TaxService` / `TaxConfig`)
Unified cross-place `Credits` (`LobbyCurrency`) settle **idempotently once** on **`MAIN MENU`**, unanimous **`RESTART FROM ZERO`**, or disconnect *(never on Revive)* and display on Lobby `Settlement` (`SA-98 Corporate Tax Audit`).
- **`BroughtInPersonalCash`:** **`0%` tax** on return.
- **Newly Earned Team Cash:** **`90%` base corporate tax** (up to `98%` with fines).
- **Newly Earned Personal Cash:** **`80%` base corporate tax** (up to `88%` with fines).
- **Crew Property-Damage Fines:** `+0.15%` to `+0.60%` per unique damaged tree/prop/lamp/wreck/traffic car (**capped at `+8.0%`**).
- **Mascot Vandalism Fine:** **`+2.5%`** on [[Mascots & Corporate Lore#Pip|Pip]] Strike 2.

---

## 3. Monetization (`ServerStorage.Data.Monetization` / `MonetizationService`)
- **Developer Products (`Products`):**
  - `TeamCash500` (`+$500` Crew Cash Drop)
  - `PersonalCash500` (`+$500` Personal Cash)
  - `RevivePack1` (`+1` Revive)
  - `RevivePack3` (`+3` Revives)
- **GamePasses (`Passes`):**
  - `TacticalFlashlight` — Wider/brighter beam optics (`FlashlightController`)
  - `CourierBoots` — `+25%` `MaxStamina` + `1.25×` stamina recovery (`SprintService`, also Lobby sprint bonus)
  - `HazardSuit` — `+25` `MaxHealth` (`MonetizationService`)

---

## 4. Lobby Meta-Progression (`Graveyard Express`, `124598324996118`)
- **7-Day Weekly Attendance (`DailyLoginService` / `DailyLoginDefs`):** Repeating UTC-day cycle: Days 1/3/6 Credits, Days 2/5 Revives, Day 4 Crew Emote (`NervousScan`, `LeanChill`, `FlashlightCheck`, `VictoryPump`, `PanicJitters`), Day 7 Jackpot Van Skin (`MidnightBlack`, `HazardYellow`, `BloodRust`, `PhosphorGreen`, `AshenSlate`) with automatic duplicate Credits/Revive fallback.
- **Cosmetics (`CosmeticDefs`):** `19` non-P2W Lobby cosmetics across `VanPaint` (including `ForestCamo`, `BoneChalk`, `BrassIndustrial`, and achievement-locked `SkinwalkerTrophy` unlocked via `ChaserSurvivor`), `Horn`, `Bobblehead`, and `FlashlightSkin` (`StandardIssue`, `HazardAmber`, `BrassAntique`, `PhosphorTac`, `CrimsonBone`, `ObsidianChrome`, browsable in Lobby `Garage` `LIGHTS` tab and Wrist PDA `Page_Supply`).
- **Pre-Game Supply Cage (`LobbySupplyDefs`):** Buy up to 3 stock & stage up to 3 items per shift (`TacticalMedkit`, `SpareJerrycan`, `RoadFlares`, `HighLumenBattery`, `StaminaShot`).
- **Crew Emotes (`LobbyEmoteDefs`):** 8 live 3D `Motor6D` co-op emotes (`CrewWave`, `NervousScan`, `DispatchSalute`, `LeanChill`, `FlashlightCheck`, `Boat`, `VictoryPump`, `PanicJitters`) + admin-exclusive cinematic emote **`Whatever`** (`giveemote`/`revokeemote`/`testwhatever`).
- **Badges:** `FirstShift`, `ChaserSurvivor`, `Shift5`, `CleanDriver`.
- **Promo Codes (`CodeDefs`):** Redeemed via Lobby `Settings` (`CodesSection`, `DataService:RedeemCode`, `NetDefs.CodeResult`).
