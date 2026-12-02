---
type: content
status: planned
place: main
tags:
  - type/content
  - status/planned
  - place/main
updated: {{date}}
---

# Feature / System Name

Back to [[00 - Dashboard]] · Architecture: [[Two-Place Architecture]] · Remotes: [[Tags, Attributes & Remotes]]

## Goal & Player Experience
- What problem does this solve or what thrill does it add?

## Studio Architecture
- **Server Service (`ServiceList`):**
- **Client Controller (`ControllerList`):**
- **Shared Config / Defs:**
- **New Remotes / Tags / Attributes:** *(verify no duplicates in [[Tags, Attributes & Remotes]])*
- **DataService Persistence (`Clockwork_Acc_v1`):**

## Rules & Compatibility Check
- [ ] Follows [[Van & Physics Gotchas]] (no anchored van parts, `CargoBox` / camera safe)
- [ ] Follows [[UI & Template Rules]] (reuses `AssetCatalog` + `UITheme`, logs placeholders in `UI_PLACEHOLDERS.md`)
- [ ] Follows [[Streaming, Collision & Creative Rules]] (`Atomic` models, non-queryable decorative VFX)
- [ ] Follows [[Camera & RenderPriority Stack]] (strip at `Camera - N`, apply at `Camera + N`)
- [ ] `AntiExploitService` exemptions added if modifying speed/movement

## QA & Sync
- [ ] `loadstring` compile check passed
- [ ] Play Solo visual & functional verification (`0` console errors)
- [ ] Saved in Roblox Studio + appended to bottom of `DEVLOG.md` + updated `GAME_DESIGN.md`
