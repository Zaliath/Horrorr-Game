---
type: monster
status: planned
place: main
killable: TBD
shiftMin: 1
model: ReplicatedStorage.Assets.Monsters.MonsterXX_Name
tags:
  - type/monster
  - status/planned
  - place/main
updated: {{date}}
---

# MonsterName (`MonsterXX_Name`)

Back to [[Monsters Index]] · Scripts: `ServerStorage.Modules.Monsters.<Name>Monster`, `<Name>Controller`

## Visual Silhouette & Model Specs
- **Scale & Proportions:** (studs `W × H × D`, matte horror palette, `5–12°` asymmetry)
- **Rig Type:** `<BoneName>Pivot + BulkMoveTo` | `Motor6D + OrigC0 + AnimSaves` | `Skinned Armature + 2-Bone IK`
- **Source Files:** `Assets/Monsters/...`

## Spawn Conditions & Habitat
- **Trigger:**
- **Shift / Contract Gate:**
- **Sanctuary / Exclusions:** (e.g., blocked by [[Wulver]] Sanctuary? `StartArea` safe?)

## Behavior & AI State Machine
1. `Idle / Stalk` —
2. `Warning / Telegraph` —
3. `Attack / Escalation` —
4. `Retreat / Despawn` —

## Counterplay, Combat & Rewards
- **Primary Counterplay:**
- **Weapon Interactions / Weak Points:**
- **BioSalvage Drops & Cash Value:**
- **Audio IDs (`rbxassetid://`):** (also add to [[Asset Folders & ID Ledger]])

## Integration Checklist
- [ ] `MonsterService` hook & `BestiaryDefs` entry
- [ ] `DeathService.ENTITY_DOSSIERS` entry
- [ ] Wrist PDA `[ ADMIN ]` spawner & Cmdr command
- [ ] `AudioController` tension/silence hook (if applicable)
- [ ] Play Solo QA + `0` console errors
