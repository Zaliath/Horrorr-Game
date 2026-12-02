---
type: content
status: live
place: both
tags:
  - type/content
  - status/live
  - place/both
  - system/economy
updated: 2026-12-02
---

# Economy, Tax, BioSalvage & Progression

Back to [[00 - Dashboard]] · Related: [[Settings & Persistence]] · [[Van Build, Upgrades & Armory]] · [[Contracts, Map & Weather]]

---

## 1. Shift Loop & Quotas (`ShiftService`)
- **Starter Cushion (Shift #1):** `$200` quota, `150 CR` brand-new account stipend, one-time `+$150 CR` `FirstShift` lobby credit bonus, pre-departure road-timer hold (`hasVanDepartedDepot`), paused Prep fuel drain, extended warehouse Purge grace (`85s` / `110s`).
- **Quota Cycle:** 4-shift quota window (`QuotaExtractionBoard` in `StartArea`) with scaling `PayoutMultiplier`, `StreakJackpot` (`0%` tax), and **Extract vs Double Down** decision when quota clears (`DoubleDownTier` boosts both payout and monster toughness `+0.25/tier`).
- **Payouts & Bonuses:**
  - Standard delivery stop: `+$100–$120` + on-time shift bonus (forfeited if stop is missed or timer hits `0:00`).
  - [[Hitchhiker]] (Shoulder variant): `+$150` tip at next delivery stop.
  - [[Contracts, Map & Weather|Polaroid Contracts]]: `+35%` to `+65%` payout / `+25%` to `+50%` salvage bonuses.
  - Roadside `SalvageChest`s: Free Credits & Jerrycans.
  - **BioSalvage (`BioSalvageService` / `BioSalvageDefs`):** Sell monster corpses & Specimen Pouch parts (`Part_SeveredClaw`, `Part_JaggedFang`, `Part_OcularGlobe`, `Part_ChitinCarapace`, `Part_WendigoAntler`) in `ChuteShop` `SELL` mode (e.g., [[Karnabo]] `$165` bounty + drops).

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
- **Cosmetics (`CosmeticDefs`):** 10 Lobby Credit cosmetics across `VanPaint`, `Horn`, and `Bobblehead`.
- **Pre-Game Supply Cage (`LobbySupplyDefs`):** Buy up to 3 stock & stage up to 3 items per shift (`TacticalMedkit`, `SpareJerrycan`, `RoadFlares`, `HighLumenBattery`, `StaminaShot`).
- **Crew Emotes (`LobbyEmoteDefs`):** 8 live 3D `Motor6D` co-op emotes (`CrewWave`, `NervousScan`, `DispatchSalute`, `LeanChill`, `FlashlightCheck`, `Boat`, `VictoryPump`, `PanicJitters`) + admin-exclusive cinematic emote **`Whatever`** (`giveemote`/`revokeemote`/`testwhatever`).
- **Badges:** `FirstShift`, `ChaserSurvivor`, `Shift5`, `CleanDriver`.
- **Promo Codes (`CodeDefs`):** Redeemed via Lobby `Settings` (`CodesSection`, `DataService:RedeemCode`, `NetDefs.CodeResult`).
