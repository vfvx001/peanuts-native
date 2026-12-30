# Village in the Shade (`0100254027E50000`)
<!-- games table row: sdk=20.5.15 | engine=its studio's Nmpl engine (renderer in an NRO) | comment=PEANUTS: Peanuts-only profile; runs on Turnip and the system driver -->

<!-- a Peanuts Native profile and note (Banana Native has none for this title). -->

Update 1.3.1 (v131072; base 1.0.0). SDK 20.5.15. Published by NIS America, on its studio's own engine ("Nmpl"): `main` is a small launcher, and the engine and its NVN renderer are in `NmplDLL.nro`, which `main` loads through `nn::ro` along with `lz4.nro` (both listed in `.nrr/village.nrr`). Modules `main`, `sdk`, plus those two NROs.

## Status

Plays on Android (current), on Turnip and on the system driver. The profile came from the NSP script's survey, and its shaders were split on a Windows PC. `pack_android.py` made a pack of 1.3.1 from the `.nup` with no `[RED]` line (76.6 MiB, all 1,112 shaders translated).

- Short runs, about 1 minute on each driver from a new save: the new-save prompt, the save slot menu, character creation and the first forest map, with the player walking around. Median 59.7 to 59.8 fps (frame time p50 16.74 ms), about 105 draws a frame, GPU busy p50 3.1 to 3.7 ms, footprint 2.2 GiB on Turnip and 1.2 GiB on the system driver. No crash, no missing shader.
- A 44-minute play session on Turnip, ended by the player: 145,306 frames on screen, 2,023 dropped, median 59.7 fps (175 readings, 49.7 to 61.8), up to 180 draws a frame, footprint 2.0 to 2.36 GiB, at most 1.49 GiB of GPU memory, no crash. The slowest frame was 0.69 s, 38 minutes in. The log does not record what was played.
- The profile has no frame-rate rows: the game runs at the app's default 60 fps cap.
- `[RED]` lines: the 13 `mtl_*` "not yet on Android" lines every run logs. The `nvnQueueResetMemoryUsageCounts` stub's line (every 256 calls) is gone since igawa6/peanuts-native#1979 (on `dev` as igawa6/peanuts-native#2443); the 44-minute session ran with that change.
- The title screen's light shafts draw right with igawa6/peanuts-native#1978 (on `dev` as igawa6/peanuts-native#2401): the title screen and menu were checked with it on the phone, no boxes.

## Tested on

- AYN Thor: Snapdragon 8 Gen 2 (Adreno 740), 16 GB, Android 13.
- Drivers: Turnip 27.0.0-R2 (Mesa 27.0.0-devel, git-2648b2059f, Vulkan 1.4.367) and the system driver (Qualcomm Adreno Vulkan Driver, build 69e13475cb, Vulkan 1.3.128).
- The Peanuts test app (`dev.nxnative.android.peanutstest`), pack built on a Windows PC.
- Played: a new save through character creation into the first forest map on both drivers; a 44-minute session on Turnip. The system driver ran only the short runs and a title screen check.

## Builds

| Version | Module | Build ID |
|---|---|---|
| 1.0.0 (v0) | `main` | `4c36bd67effc6f7a51f6fb85715c60b6` |
| 1.3.1 (v131072) | `main` | `8a367b36955ba1c7dd93e8ee25a161b7` |
| | `sdk` | `190030518b5d64e5d87b84bc54661af9` |

Both builds share the SDK module. The personal build packages 1.3.1. The base build has not been booted on hardware.

## What it needs

| Setting | Where | Why |
|---|---|---|
| `modules main sdk` | `game.tsv` | every module `main` imports from; the NROs are collected by the rewrite stage |
| `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `sys_resource 0x0` (stack and app pool at the defaults) | `game.tsv` | the survey's guess (`games/profile_guess.py`), and it holds: the game has no virtual address memory and sets a 3.11 GB heap once (`[mem] heap 3.11 GB (heap region 3.25 GB)`), inside the 4 GB guest block (heap at +0x30000000, alias and stack regions 256 MB each). The 44-minute Turnip run peaked at a 2.36 GiB footprint |
| `shader_groups /data/=data /.nrr/=nrr` | `game.tsv` | the personal scan groups the data archives separately from the engine |

## Preparing one version on Android

The profile covers 1.0.0 and 1.3.1. Separate full scans found 1,116 shaders in 1.0.0 and 1,112 in 1.3.1. The update drops four vertex shaders and adds none. Their map rows have no version prefix because they first appear in the base. Without `shader_optional.tsv`, Prepare treats an update-only scan as incomplete.

The optional table lists exactly those four base-only keys. Keep them in the shared map and pairs for 1.0.0. Recheck the difference between independent scans when adding a build.

## Personal build verification before the merge

Retroid Pocket 6, 2026-12-16, Peanuts Native personal, PurpleVK 26.3.0-devel (git-62ac221a33) only. The log confirms the 1.3.1 pack and update match. It reached frame 5,700 before a user stop with no crash recorded. The 300-frame window ending at frame 5,400 showed zero drops and a 16.56 ms p99 on-screen interval (about 60 fps at the prompt).

macOS, 2026-12-16. The test APK includes the runtime profile. All 1,272 Vulkan modules passed spirv-val for Vulkan 1.3.

Scanning both builds found 1,116 shaders (165 vertex, 734 pixel, 215 compute and 2 geometry). The full scan took 25.35 s across 6,361 RomFS files. The targeted scan read six files in 2.71 s. The map, facts, shader pairs and PSO pairs matched byte for byte.

## Upstream 1.3.1 shader scan

- RomFS (1.3.1): 3,186 files, 4.04 GB. Nine `FAFULLFS` archives `data/*_1_00.dat` (`map`, `fairy`, `texture`, `misc`, `bgm`, `se`, `shader`, `msg`), with a name table at the end. 2,047 `data/navi/*.navi`, 939 `data/script/*.lub`, 189 `data/database` files, the two NROs and the NRR.
- The shaders are the engine's `NMPL_NVN SHADER` records, one stage each, holding a GLSLC control section and code area ([Nmpl records](../../peanuts-docs/reference/shaders.md#nmpl_nvn-shader-records-in-the-nmpl-engine)). They are in the `.fxdat` files of `data/shader_1_00.dat` (140 records), in `data/fairy_1_00.dat` (54) and built into `NmplDLL.nro` (1,149).
- Fast Prepare: `shader_files.tsv` lists the 3 files a full split found shaders in (`NmplDLL.nro`, `data/fairy_1_00.dat`, `data/shader_1_00.dat`). On the Windows PC the full split took 24 s and the targeted split 4 s, and the targeted split's four tables match the full split's byte for byte.
- `shader_split.py` found 1,112 unique shaders: 734 pixel, 161 vertex, 215 compute and 2 geometry. By group, 918 are `engine` and 194 are `data`. All 161 vertex shaders are single-stage programs paired with one cover pixel shader (`3b64edce246f26e2`).

## RP6 verification on the PR build

On the Retroid Pocket 6 (Qualcomm QCS8550, Android 13, 11.0 GiB OS-visible RAM), [PR #3344](https://github.com/igawa6/peanuts-native/pull/3344) prepared and ran both versions from commit `ef129fd2` with PurpleVK 26.3.0-devel (git-62ac221a33). Each version reached the crops from a fresh save during the 115-second smoke route, with no crash and a 60.0 FPS median in the host frame-pacing samples.

- 1.0.0, main build `4c36bd67effc6f7a51f6fb85715c60b6`, last sampled frame 6,828.
- 1.3.1, main build `8a367b36955ba1c7dd93e8ee25a161b7`, last sampled frame 6,822.

## Open

- The system driver ran only short runs.

## Found on this game

- [NMPL_NVN shader records in the Nmpl engine](../../peanuts-docs/reference/shaders.md#nmpl_nvn-shader-records-in-the-nmpl-engine): the split's reader for them.
