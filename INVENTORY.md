# Kerosene change inventory

The integration base is ACDevkit main at `9bdbe08` (0.11.1-alpha). The older patches start at `e185d44` (0.11.0-alpha). All four versions share the same toggle. Applying both historical patches to current code would duplicate the implementation.

| Revision | Preserved work and disposition |
|---|---|
| `archive/nve.1` | Original default-off toggle, local rider and passenger tracking, per-frame protection, model fallback, cleanup on character change, exit or disable, Remember Options and two restart sessions. Mode 1 alone left an inverted-landing exception. |
| `archive/nve.2` | Full second patch. Adds flag 1107 with ownership tracking, reapplication after a game reset and suppression of on-foot fall recovery while mounted. Includes simulated upside-down landing and flag restoration. Test 2 and the regular NVE.2 ZIP carry the same ASI. |
| [PR #161](https://github.com/ACDevkit/Kerosene/pull/161) | `feature/no-vehicle-ejection` and `archive/pr-161` keep `7444516` unchanged. Ported NVE.1 to 0.11.1, expanded driver/passenger tests and localized label and help. [#107](https://github.com/ACDevkit/Kerosene/pull/107) is a separate proposal by menger288. |
| `fix/inverted-landing` | Merged NVE.2 behavior into the PR version. The sole overlapping test hunk retains both the bicycle driver check and the tilt flag check. |
| `v0.11.1-alpha+nve.3` | Combined experimental release. No loader changes, vehicle physics edits, forced reseating, teleportation or networking. |

## Runtime and test map

- `src/kerosene.h` stores the new state. `src/player.cpp` adds the menu row after No Ragdoll, checks build 1794606036 and native availability, searches the motorcycle and bicycle model group, applies mode 1 and resets mode 0. It tracks the old rider and clears flag 1107 only if this plugin set it. The existing Remember Options implementation saves the toggle without a new settings file.
- The existing `sdk/vicehook/inc/natives.h` wrappers for IS_PED_ON_ANY_BIKE, GET_VEHICLE_PED_IS_USING, SET_PED_CAN_BE_KNOCKED_OFF_VEHICLE, GET_PED_CONFIG_FLAG and SET_PED_CONFIG_FLAG are reused. No SDK fork or second wrapper layer was needed. `src/version.h` distinguishes the combined plugin.
- Eight locale files carry the new strings. The validator checks format placeholders and both menu keys. The upstream Chinese catalog has 37 extra keys, preserved pending language review.
- `tests/sim/sim.cpp` models both seats, transient on-foot state, native arguments, reset, switching, fallback and persistence. `tests/sim/run_sim.sh` schedules the sessions. `maintenance/simulator.py` builds fixtures from the shipped lists and checks a pinned ViceHook database in an isolated temporary directory.

## Evidence and boundaries

Original ASI SHA-256 prefixes are `267865e0782b965` (NVE.1), `3784c4c6fedf71e` (NVE.2), `0141adcaac30028` (PR build) and `65ef4e2d21a098c` (stock 0.11.0). The NVE.2 patch reproduces the old tracked working tree. The earlier installer and pad test folders are fixtures. Local binary inspection, game-specific dumps and emulation harness inputs are excluded. No live impact threshold or compatibility with all loaders is established.

## All files changed against upstream

The maintainer script handles builds, validation, packaging, SHA-256 checks, staging and upstream comparisons. The workflow runs release checks for pushes and pull requests. Templates and guides cover contributions and rollback. Recheck this list with `git diff --name-only upstream-clean HEAD` when updating the baseline.

- `.github/ISSUE_TEMPLATE/optimized.md`
- `.github/PULL_REQUEST_TEMPLATE.md`
- `.github/workflows/windows.yml`
- `CHANGELOG.md`
- `CONTRIBUTING.md`
- `DEVELOPMENT.md`
- `INSTALL.md`
- `INVENTORY.md`
- `README.md`
- `data/locales/de-DE.ini`
- `data/locales/en-US.ini`
- `data/locales/es-MX.ini`
- `data/locales/fr-FR.ini`
- `data/locales/pt-BR.ini`
- `data/locales/ru-RU.ini`
- `data/locales/tr-TR.ini`
- `data/locales/zh-CN.ini`
- `maintenance/project.py`
- `maintenance/simulator.py`
- `maintenance/version.txt`
- `src/kerosene.h`
- `src/player.cpp`
- `src/version.h`
- `tests/sim/run_sim.sh`
- `tests/sim/sim.cpp`
