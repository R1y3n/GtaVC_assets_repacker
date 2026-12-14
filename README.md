# GTA Vice City Depack/Repack Tool

`depack_repack.py` unpacks GTA Vice City proprietary assets into raw files and repacks them back with **100% binary fidelity** (no recompression, no asset modification).

Script: `/home/hp/vicecity/gta-vice-city_202110/iso/depack_repack.py`

## Requirements

- Python 3
- Enough disk space for extracted + repacked output (the game is ~3 GB; plan for ~3 GB extracted and ~3 GB repacked)
- Source/original game files should be treated as read-only

## Commands

### 1) Depack (unpack)

Extracts assets from the original game directory into a clean extracted directory and writes `manifest.json`.

```bash
python3 /home/hp/vicecity/gta-vice-city_202110/iso/depack_repack.py depack \
  --source /home/hp/vicecity/gta-vice-city_202110/iso/installed_game \
  --extracted /home/hp/vicecity/gta-vice-city_202110/iso/extracted_v2
```

### 2) Repack

Rebuilds game files from the extracted raw files using the manifest (no original source needed).

```bash
python3 /home/hp/vicecity/gta-vice-city_202110/iso/depack_repack.py repack \
  --extracted /home/hp/vicecity/gta-vice-city_202110/iso/extracted_v2 \
  --output /home/hp/vicecity/gta-vice-city_202110/iso/repacked_v2
```

### 3) Verify (binary compare)

Compares original vs repacked files byte-for-byte.

```bash
python3 /home/hp/vicecity/gta-vice-city_202110/iso/depack_repack.py verify \
  --original /home/hp/vicecity/gta-vice-city_202110/iso/installed_game \
  --repacked /home/hp/vicecity/gta-vice-city_202110/iso/repacked_v2
```

Expected success output ends with:

```text
[VERIFY] 100% binary match confirmed.
```

## Full round-trip example

```bash
cd /home/hp/vicecity/gta-vice-city_202110/iso

# clean work dirs (keep installed_game)
rm -rf extracted_v2 repacked_v2

# unpack
python3 depack_repack.py depack \
  --source installed_game \
  --extracted extracted_v2

# repack
python3 depack_repack.py repack \
  --extracted extracted_v2 \
  --output repacked_v2

# verify (must be 100% identical)
python3 depack_repack.py verify \
  --original installed_game \
  --repacked repacked_v2
```

## What gets unpacked

- `models/gta3.img` + `models/gta3.dir` -> raw member files in `extracted/.../models/gta3.img.entries/`; `.dir` is rebuilt byte-identically from manifest metadata (no original `.dir` file stored)
- `anim/cuts.img` + `anim/cuts.dir` -> raw member files in `extracted/.../anim/cuts.img.entries/`; `.dir` is rebuilt byte-identically from manifest metadata
- `Audio/sfx.RAW` + `Audio/sfx.SDT` -> RAW extracted into per-entry raw chunks in `Audio/sfx.RAW.entries/`; SDT rebuilt byte-identically from manifest metadata (no original RAW/SDT container files stored)
- Other files (TXD/DFF/COL/IFP/DAT/IDE/IPL/GXT/ADF/WAV/MP3/EXE/etc.) -> raw byte-for-byte copies (these are already standalone raw assets; no container to unpack)

## Notes

- Use a **clean** `--extracted` / `--output` directory for each run.
- Do **not** pipe the command to `head` (e.g. `| head`) — that can kill the process early via SIGPIPE. If you want to save output, redirect to a log file:

```bash
python3 depack_repack.py depack --source installed_game --extracted extracted_v2 > /tmp/opencode/depack.log 2>&1
tail -n 30 /tmp/opencode/depack.log
```

- The tool is streaming/low-memory (chunked I/O); it does not load whole IMG/RAW archives into RAM.
- Repack reconstructs IMG/DIR and SDT/RAW using the original index/bytes for byte-identical output.

## Verified result (this workspace)

A full round-trip was verified in this workspace:

- Original: `/home/hp/vicecity/gta-vice-city_202110/iso/installed_game`
- Repacked: rebuilt from extracted raw files
- Verify summary: `1437/1437 OK, 0 missing, 0 mismatched, 0 extra`
- Result: **100% binary match confirmed**

## Depacking logs:
<details>
<summary>Click to expand depacking logs</summary>

```
[DEPACK] Mss32.dll -> raw copy
[DEPACK] compress_assets.py -> raw copy
[DEPACK] extract_all.py -> raw copy
[DEPACK] gta-vc.exe -> raw copy
[DEPACK] gta-vc.exe.bak -> raw copy
[DEPACK] repack_assets.sh -> raw copy
[DEPACK] mss/Mp3dec.asi -> raw copy
[DEPACK] mss/Mssa3d.m3d -> raw copy
[DEPACK] mss/Mssa3d2.m3d -> raw copy
[DEPACK] mss/Mssds3dh.m3d -> raw copy
[DEPACK] mss/Mssds3ds.m3d -> raw copy
[DEPACK] mss/Msseax.m3d -> raw copy
[DEPACK] mss/Mssfast.m3d -> raw copy
[DEPACK] mss/Mssrsx.m3d -> raw copy
[DEPACK] mss/Reverb3.flt -> raw copy
[DEPACK] mss/msseax3.m3d -> raw copy
[DEPACK] data/Cullzone.dat -> raw copy
[DEPACK] data/Cullzoneempty.dat -> raw copy
[DEPACK] data/WATERPRO.DAT -> raw copy
[DEPACK] data/animviewer.dat -> raw copy
[DEPACK] data/carcols.dat -> raw copy
[DEPACK] data/debug.sc -> raw copy
[DEPACK] data/default.dat -> raw copy
[DEPACK] data/default.ide -> raw copy
[DEPACK] data/fistfite.dat -> raw copy
[DEPACK] data/gta_vc.dat -> raw copy
[DEPACK] data/handling.cfg -> raw copy
[DEPACK] data/info.zon -> raw copy
[DEPACK] data/main.sc -> raw copy
[DEPACK] data/main.scm -> raw copy
[DEPACK] data/map.zon -> raw copy
[DEPACK] data/navig.zon -> raw copy
[DEPACK] data/object.dat -> raw copy
[DEPACK] data/occlu.ipl -> raw copy
[DEPACK] data/particle.cfg -> raw copy
[DEPACK] data/ped.dat -> raw copy
[DEPACK] data/pedgrp.dat -> raw copy
[DEPACK] data/pedstats.dat -> raw copy
[DEPACK] data/surface.dat -> raw copy
[DEPACK] data/timecyc.dat -> raw copy
[DEPACK] data/train.dat -> raw copy
[DEPACK] data/train2.dat -> raw copy
[DEPACK] data/water.dat -> raw copy
[DEPACK] data/weapon.dat -> raw copy
[DEPACK] data/maps/cull.ipl -> raw copy
[DEPACK] data/maps/generic.ide -> raw copy
[DEPACK] data/maps/map0.dat -> raw copy
[DEPACK] data/maps/map1.dat -> raw copy
[DEPACK] data/maps/map2.dat -> raw copy
[DEPACK] data/maps/map3.dat -> raw copy
[DEPACK] data/maps/map4.dat -> raw copy
[DEPACK] data/maps/map5.dat -> raw copy
[DEPACK] data/maps/map6.dat -> raw copy
[DEPACK] data/maps/map7.dat -> raw copy
[DEPACK] data/maps/paths.ipl -> raw copy
[DEPACK] data/maps/lawyers/lawyers.col -> raw copy
[DEPACK] data/maps/lawyers/lawyers.ide -> raw copy
[DEPACK] data/maps/lawyers/lawyers.ipl -> raw copy
[DEPACK] data/maps/bridge/bridge.col -> raw copy
[DEPACK] data/maps/bridge/bridge.ide -> raw copy
[DEPACK] data/maps/bridge/bridge.ipl -> raw copy
[DEPACK] data/maps/concerth/concerth.col -> raw copy
[DEPACK] data/maps/concerth/concerth.ide -> raw copy
[DEPACK] data/maps/concerth/concerth.ipl -> raw copy
[DEPACK] data/maps/starisl/starisl.col -> raw copy
[DEPACK] data/maps/starisl/starisl.ide -> raw copy
[DEPACK] data/maps/starisl/starisl.ipl -> raw copy
[DEPACK] data/maps/washintn/washintn.col -> raw copy
[DEPACK] data/maps/washintn/washintn.ide -> raw copy
[DEPACK] data/maps/washintn/washintn.ipl -> raw copy
[DEPACK] data/maps/mall/mall.col -> raw copy
[DEPACK] data/maps/mall/mall.ide -> raw copy
[DEPACK] data/maps/mall/mall.ipl -> raw copy
[DEPACK] data/maps/golf/golf.col -> raw copy
[DEPACK] data/maps/golf/golf.ide -> raw copy
[DEPACK] data/maps/golf/golf.ipl -> raw copy
[DEPACK] data/maps/oceandn/oceandN.col -> raw copy
[DEPACK] data/maps/oceandn/oceandN.ide -> raw copy
[DEPACK] data/maps/oceandn/oceandN.ipl -> raw copy
[DEPACK] data/maps/nbeachbt/nbeachbt.col -> raw copy
[DEPACK] data/maps/nbeachbt/nbeachbt.ide -> raw copy
[DEPACK] data/maps/nbeachbt/nbeachbt.ipl -> raw copy
[DEPACK] data/maps/bar/bar.ide -> raw copy
[DEPACK] data/maps/stripclb/stripclb.col -> raw copy
[DEPACK] data/maps/stripclb/stripclb.ide -> raw copy
[DEPACK] data/maps/stripclb/stripclb.ipl -> raw copy
[DEPACK] data/maps/islandsf/islandsf.col -> raw copy
[DEPACK] data/maps/islandsf/islandsf.ide -> raw copy
[DEPACK] data/maps/islandsf/islandsf.ipl -> raw copy
[DEPACK] data/maps/airportN/airportN.col -> raw copy
[DEPACK] data/maps/airportN/airportN.ide -> raw copy
[DEPACK] data/maps/airportN/airportN.ipl -> raw copy
[DEPACK] data/maps/hotel/hotel.col -> raw copy
[DEPACK] data/maps/hotel/hotel.ide -> raw copy
[DEPACK] data/maps/hotel/hotel.ipl -> raw copy
[DEPACK] data/maps/downtown/downtown.col -> raw copy
[DEPACK] data/maps/downtown/downtown.ide -> raw copy
[DEPACK] data/maps/downtown/downtown.ipl -> raw copy
[DEPACK] data/maps/stadint/stadint.col -> raw copy
[DEPACK] data/maps/stadint/stadint.ide -> raw copy
[DEPACK] data/maps/stadint/stadint.ipl -> raw copy
[DEPACK] data/maps/littleha/littleha.col -> raw copy
[DEPACK] data/maps/littleha/littleha.ide -> raw copy
[DEPACK] data/maps/littleha/littleha.ipl -> raw copy
[DEPACK] data/maps/haitiN/haitiN.ide -> raw copy
[DEPACK] data/maps/haitiN/haitin.col -> raw copy
[DEPACK] data/maps/haitiN/haitin.ipl -> raw copy
[DEPACK] data/maps/bank/bank.col -> raw copy
[DEPACK] data/maps/bank/bank.ide -> raw copy
[DEPACK] data/maps/bank/bank.ipl -> raw copy
[DEPACK] data/maps/downtows/downtows.col -> raw copy
[DEPACK] data/maps/downtows/downtows.ide -> raw copy
[DEPACK] data/maps/downtows/downtows.ipl -> raw copy
[DEPACK] data/maps/nbeachw/nbeachw.col -> raw copy
[DEPACK] data/maps/nbeachw/nbeachw.ide -> raw copy
[DEPACK] data/maps/nbeachw/nbeachw.ipl -> raw copy
[DEPACK] data/maps/cisland/cisland.col -> raw copy
[DEPACK] data/maps/cisland/cisland.ide -> raw copy
[DEPACK] data/maps/cisland/cisland.ipl -> raw copy
[DEPACK] data/maps/club/CLUB.col -> raw copy
[DEPACK] data/maps/club/CLUB.ipl -> raw copy
[DEPACK] data/maps/club/club.ide -> raw copy
[DEPACK] data/maps/mansion/mansion.col -> raw copy
[DEPACK] data/maps/mansion/mansion.ide -> raw copy
[DEPACK] data/maps/mansion/mansion.ipl -> raw copy
[DEPACK] data/maps/haiti/haiti.col -> raw copy
[DEPACK] data/maps/haiti/haiti.ide -> raw copy
[DEPACK] data/maps/haiti/haiti.ipl -> raw copy
[DEPACK] data/maps/yacht/yacht.col -> raw copy
[DEPACK] data/maps/yacht/yacht.ide -> raw copy
[DEPACK] data/maps/yacht/yacht.ipl -> raw copy
[DEPACK] data/maps/nbeach/nbeach.col -> raw copy
[DEPACK] data/maps/nbeach/nbeach.ide -> raw copy
[DEPACK] data/maps/nbeach/nbeach.ipl -> raw copy
[DEPACK] data/maps/airport/airport.col -> raw copy
[DEPACK] data/maps/airport/airport.ide -> raw copy
[DEPACK] data/maps/airport/airport.ipl -> raw copy
[DEPACK] data/maps/washints/washints.col -> raw copy
[DEPACK] data/maps/washints/washints.ide -> raw copy
[DEPACK] data/maps/washints/washints.ipl -> raw copy
[DEPACK] data/maps/oceandrv/oceandrv.col -> raw copy
[DEPACK] data/maps/oceandrv/oceandrv.ide -> raw copy
[DEPACK] data/maps/oceandrv/oceandrv.ipl -> raw copy
[DEPACK] data/maps/docks/docks.col -> raw copy
[DEPACK] data/maps/docks/docks.ide -> raw copy
[DEPACK] data/maps/docks/docks.ipl -> raw copy
[DEPACK] data/paths/flight.dat -> raw copy
[DEPACK] data/paths/flight2.dat -> raw copy
[DEPACK] data/paths/flight3.dat -> raw copy
[DEPACK] data/paths/spath0.dat -> raw copy
[DEPACK] TEXT/american.gxt -> raw copy
[DEPACK] TEXT/french.gxt -> raw copy
[DEPACK] TEXT/german.gxt -> raw copy
[DEPACK] TEXT/italian.gxt -> raw copy
[DEPACK] TEXT/spanish.gxt -> raw copy
[DEPACK] Icons/app.ico -> raw copy
[DEPACK] Icons/bin.ico -> raw copy
[DEPACK] skins/texture_guide.jpg -> raw copy
[DEPACK] mp3/MP3Report.txt -> raw copy
[DEPACK] txd/INTRO3.TXD -> raw copy
[DEPACK] txd/LOADSC0.TXD -> raw copy
[DEPACK] txd/LOADSC1.TXD -> raw copy
[DEPACK] txd/LOADSC10.TXD -> raw copy
[DEPACK] txd/LOADSC11.TXD -> raw copy
[DEPACK] txd/LOADSC12.TXD -> raw copy
[DEPACK] txd/LOADSC13.TXD -> raw copy
[DEPACK] txd/LOADSC2.TXD -> raw copy
[DEPACK] txd/LOADSC3.TXD -> raw copy
[DEPACK] txd/LOADSC4.TXD -> raw copy
[DEPACK] txd/LOADSC5.TXD -> raw copy
[DEPACK] txd/LOADSC6.TXD -> raw copy
[DEPACK] txd/LOADSC7.TXD -> raw copy
[DEPACK] txd/LOADSC8.TXD -> raw copy
[DEPACK] txd/LOADSC9.TXD -> raw copy
[DEPACK] txd/NEWS.TXD -> raw copy
[DEPACK] txd/SPLASH1.TXD -> raw copy
[DEPACK] txd/SPLASH2.TXD -> raw copy
[DEPACK] txd/SPLASH3.TXD -> raw copy
[DEPACK] txd/intro1.txd -> raw copy
[DEPACK] txd/intro2.txd -> raw copy
[DEPACK] txd/intro4.txd -> raw copy
[DEPACK] txd/outro.txd -> raw copy
[DEPACK] Audio/AirHornL.wav -> raw copy
[DEPACK] Audio/AirHornR.wav -> raw copy
[DEPACK] Audio/BAR_1.wav -> raw copy
[DEPACK] Audio/BAR_2.wav -> raw copy
[DEPACK] Audio/BAR_3.wav -> raw copy
[DEPACK] Audio/BAR_4.wav -> raw copy
[DEPACK] Audio/BAR_5.wav -> raw copy
[DEPACK] Audio/BAR_6.wav -> raw copy
[DEPACK] Audio/BAR_7.wav -> raw copy
[DEPACK] Audio/BAR_8.wav -> raw copy
[DEPACK] Audio/BK4_35a.wav -> raw copy
[DEPACK] Audio/BK4_35b.wav -> raw copy
[DEPACK] Audio/BK4_40a.wav -> raw copy
[DEPACK] Audio/BeachAmb.mp3 -> raw copy
[DEPACK] Audio/BikeRev.wav -> raw copy
[DEPACK] Audio/BlowRoof.wav -> raw copy
[DEPACK] Audio/CameraL.wav -> raw copy
[DEPACK] Audio/CameraR.wav -> raw copy
[DEPACK] Audio/CarRev.wav -> raw copy
[DEPACK] Audio/Cheer1.wav -> raw copy
[DEPACK] Audio/Cheer2.wav -> raw copy
[DEPACK] Audio/Cheer3.wav -> raw copy
[DEPACK] Audio/Cheer4.wav -> raw copy
[DEPACK] Audio/City.mp3 -> raw copy
[DEPACK] Audio/DirtRing.mp3 -> raw copy
[DEPACK] Audio/EMOTION.adf -> raw copy
[DEPACK] Audio/ESPANT.adf -> raw copy
[DEPACK] Audio/FEVER.adf -> raw copy
[DEPACK] Audio/FIST.mp3 -> raw copy
[DEPACK] Audio/FLASH.adf -> raw copy
[DEPACK] Audio/Glight.mp3 -> raw copy
[DEPACK] Audio/HCity.mp3 -> raw copy
[DEPACK] Audio/Hbeach.mp3 -> raw copy
[DEPACK] Audio/Hotel.mp3 -> raw copy
[DEPACK] Audio/Hwater.mp3 -> raw copy
[DEPACK] Audio/InLift.wav -> raw copy
[DEPACK] Audio/KCHAT.adf -> raw copy
[DEPACK] Audio/Law4Riot.mp3 -> raw copy
[DEPACK] Audio/LiftBel.wav -> raw copy
[DEPACK] Audio/LiftCl.wav -> raw copy
[DEPACK] Audio/LiftOp.wav -> raw copy
[DEPACK] Audio/LiftRun.wav -> raw copy
[DEPACK] Audio/Malibu.mp3 -> raw copy
[DEPACK] Audio/MallAmb.mp3 -> raw copy
[DEPACK] Audio/MobR1.wav -> raw copy
[DEPACK] Audio/OOH1.wav -> raw copy
[DEPACK] Audio/OOH2.wav -> raw copy
[DEPACK] Audio/PHIL211.wav -> raw copy
[DEPACK] Audio/SFX_01.wav -> raw copy
[DEPACK] Audio/SFX_02.wav -> raw copy
[DEPACK] Audio/STRIP_1.wav -> raw copy
[DEPACK] Audio/STRIP_2.wav -> raw copy
[DEPACK] Audio/STRIP_3.wav -> raw copy
[DEPACK] Audio/STRIP_4.wav -> raw copy
[DEPACK] Audio/STRIP_5.wav -> raw copy
[DEPACK] Audio/STRIP_6.wav -> raw copy
[DEPACK] Audio/STRIP_7.wav -> raw copy
[DEPACK] Audio/STRIP_8.wav -> raw copy
[DEPACK] Audio/STRIP_9.wav -> raw copy
[DEPACK] Audio/SnipSCRL.wav -> raw copy
[DEPACK] Audio/SnipShort.wav -> raw copy
[DEPACK] Audio/Strip.mp3 -> raw copy
[DEPACK] Audio/VCPR.adf -> raw copy
[DEPACK] Audio/VROCK.adf -> raw copy
[DEPACK] Audio/WAVE.adf -> raw copy
[DEPACK] Audio/WILD.adf -> raw copy
[DEPACK] Audio/Water.mp3 -> raw copy
[DEPACK] Audio/ambsil.mp3 -> raw copy
[DEPACK] Audio/ass_1.mp3 -> raw copy
[DEPACK] Audio/ass_1.wav -> raw copy
[DEPACK] Audio/ass_10.wav -> raw copy
[DEPACK] Audio/ass_11.wav -> raw copy
[DEPACK] Audio/ass_12.wav -> raw copy
[DEPACK] Audio/ass_13.wav -> raw copy
[DEPACK] Audio/ass_14.wav -> raw copy
[DEPACK] Audio/ass_2.mp3 -> raw copy
[DEPACK] Audio/ass_2.wav -> raw copy
[DEPACK] Audio/ass_3.wav -> raw copy
[DEPACK] Audio/ass_4.wav -> raw copy
[DEPACK] Audio/ass_5.wav -> raw copy
[DEPACK] Audio/ass_6.wav -> raw copy
[DEPACK] Audio/ass_7.wav -> raw copy
[DEPACK] Audio/ass_8.wav -> raw copy
[DEPACK] Audio/ass_9.wav -> raw copy
[DEPACK] Audio/band_01.wav -> raw copy
[DEPACK] Audio/band_02.wav -> raw copy
[DEPACK] Audio/band_03.wav -> raw copy
[DEPACK] Audio/band_04.wav -> raw copy
[DEPACK] Audio/band_05.wav -> raw copy
[DEPACK] Audio/band_06.wav -> raw copy
[DEPACK] Audio/band_07.wav -> raw copy
[DEPACK] Audio/band_08.wav -> raw copy
[DEPACK] Audio/bank_1.mp3 -> raw copy
[DEPACK] Audio/bank_2a.mp3 -> raw copy
[DEPACK] Audio/bank_2b.mp3 -> raw copy
[DEPACK] Audio/bank_3a.mp3 -> raw copy
[DEPACK] Audio/bank_3b.mp3 -> raw copy
[DEPACK] Audio/bank_4.mp3 -> raw copy
[DEPACK] Audio/bclosed.mp3 -> raw copy
[DEPACK] Audio/bike1_1.wav -> raw copy
[DEPACK] Audio/bike1_2.wav -> raw copy
[DEPACK] Audio/bike1_3.wav -> raw copy
[DEPACK] Audio/bike_1.mp3 -> raw copy
[DEPACK] Audio/bike_2.mp3 -> raw copy
[DEPACK] Audio/bike_3.mp3 -> raw copy
[DEPACK] Audio/bjm1_20.wav -> raw copy
[DEPACK] Audio/bjm1_4.wav -> raw copy
[DEPACK] Audio/bjm1_5.wav -> raw copy
[DEPACK] Audio/bk4_12a.wav -> raw copy
[DEPACK] Audio/bk4_12b.wav -> raw copy
[DEPACK] Audio/bk4_12c.wav -> raw copy
[DEPACK] Audio/bk4_14a.wav -> raw copy
[DEPACK] Audio/bk4_14b.wav -> raw copy
[DEPACK] Audio/bk4_19a.wav -> raw copy
[DEPACK] Audio/bk4_19b.wav -> raw copy
[DEPACK] Audio/bk4_20a.wav -> raw copy
[DEPACK] Audio/bk4_20b.wav -> raw copy
[DEPACK] Audio/bk4_23a.wav -> raw copy
[DEPACK] Audio/bk4_23b.wav -> raw copy
[DEPACK] Audio/bk4_23c.wav -> raw copy
[DEPACK] Audio/bk4_23d.wav -> raw copy
[DEPACK] Audio/bk4_24a.wav -> raw copy
[DEPACK] Audio/bk4_24b.wav -> raw copy
[DEPACK] Audio/bk4_31a.wav -> raw copy
[DEPACK] Audio/bk4_31b.wav -> raw copy
[DEPACK] Audio/bk4_34a.wav -> raw copy
[DEPACK] Audio/bk4_34b.wav -> raw copy
[DEPACK] Audio/bk4_40b.wav -> raw copy
[DEPACK] Audio/bnk1_1.wav -> raw copy
[DEPACK] Audio/bnk1_10.wav -> raw copy
[DEPACK] Audio/bnk1_11.wav -> raw copy
[DEPACK] Audio/bnk1_12.wav -> raw copy
[DEPACK] Audio/bnk1_13.wav -> raw copy
[DEPACK] Audio/bnk1_14.wav -> raw copy
[DEPACK] Audio/bnk1_2.wav -> raw copy
[DEPACK] Audio/bnk1_3.wav -> raw copy
[DEPACK] Audio/bnk1_4.wav -> raw copy
[DEPACK] Audio/bnk1_5.wav -> raw copy
[DEPACK] Audio/bnk1_6.wav -> raw copy
[DEPACK] Audio/bnk1_7.wav -> raw copy
[DEPACK] Audio/bnk1_8.wav -> raw copy
[DEPACK] Audio/bnk2_1.wav -> raw copy
[DEPACK] Audio/bnk2_2.wav -> raw copy
[DEPACK] Audio/bnk2_3.wav -> raw copy
[DEPACK] Audio/bnk2_4.wav -> raw copy
[DEPACK] Audio/bnk2_5.wav -> raw copy
[DEPACK] Audio/bnk2_6.wav -> raw copy
[DEPACK] Audio/bnk2_7.wav -> raw copy
[DEPACK] Audio/bnk2_8.wav -> raw copy
[DEPACK] Audio/bnk2_9.wav -> raw copy
[DEPACK] Audio/bnk3_1.wav -> raw copy
[DEPACK] Audio/bnk3_2.wav -> raw copy
[DEPACK] Audio/bnk3_3a.wav -> raw copy
[DEPACK] Audio/bnk3_3b.wav -> raw copy
[DEPACK] Audio/bnk3_3c.wav -> raw copy
[DEPACK] Audio/bnk3_4a.wav -> raw copy
[DEPACK] Audio/bnk3_4b.wav -> raw copy
[DEPACK] Audio/bnk3_4c.wav -> raw copy
[DEPACK] Audio/bnk422a.wav -> raw copy
[DEPACK] Audio/bnk422b.wav -> raw copy
[DEPACK] Audio/bnk450a.wav -> raw copy
[DEPACK] Audio/bnk450b.wav -> raw copy
[DEPACK] Audio/bnk4_1.wav -> raw copy
[DEPACK] Audio/bnk4_10.wav -> raw copy
[DEPACK] Audio/bnk4_11.wav -> raw copy
[DEPACK] Audio/bnk4_13.wav -> raw copy
[DEPACK] Audio/bnk4_15.wav -> raw copy
[DEPACK] Audio/bnk4_16.wav -> raw copy
[DEPACK] Audio/bnk4_17.wav -> raw copy
[DEPACK] Audio/bnk4_18.wav -> raw copy
[DEPACK] Audio/bnk4_2.wav -> raw copy
[DEPACK] Audio/bnk4_21.wav -> raw copy
[DEPACK] Audio/bnk4_25.wav -> raw copy
[DEPACK] Audio/bnk4_26.wav -> raw copy
[DEPACK] Audio/bnk4_27.wav -> raw copy
[DEPACK] Audio/bnk4_28.wav -> raw copy
[DEPACK] Audio/bnk4_29.wav -> raw copy
[DEPACK] Audio/bnk4_30.wav -> raw copy
[DEPACK] Audio/bnk4_32.wav -> raw copy
[DEPACK] Audio/bnk4_36.wav -> raw copy
[DEPACK] Audio/bnk4_37.wav -> raw copy
[DEPACK] Audio/bnk4_38.wav -> raw copy
[DEPACK] Audio/bnk4_39.wav -> raw copy
[DEPACK] Audio/bnk4_3a.wav -> raw copy
[DEPACK] Audio/bnk4_3b.wav -> raw copy
[DEPACK] Audio/bnk4_3c.wav -> raw copy
[DEPACK] Audio/bnk4_3d.wav -> raw copy
[DEPACK] Audio/bnk4_3e.wav -> raw copy
[DEPACK] Audio/bnk4_3f.wav -> raw copy
[DEPACK] Audio/bnk4_3g.wav -> raw copy
[DEPACK] Audio/bnk4_3h.wav -> raw copy
[DEPACK] Audio/bnk4_3i.wav -> raw copy
[DEPACK] Audio/bnk4_3j.wav -> raw copy
[DEPACK] Audio/bnk4_3k.wav -> raw copy
[DEPACK] Audio/bnk4_3m.wav -> raw copy
[DEPACK] Audio/bnk4_3o.wav -> raw copy
[DEPACK] Audio/bnk4_3p.wav -> raw copy
[DEPACK] Audio/bnk4_3q.wav -> raw copy
[DEPACK] Audio/bnk4_3r.wav -> raw copy
[DEPACK] Audio/bnk4_3s.wav -> raw copy
[DEPACK] Audio/bnk4_3t.wav -> raw copy
[DEPACK] Audio/bnk4_3u.wav -> raw copy
[DEPACK] Audio/bnk4_3v.wav -> raw copy
[DEPACK] Audio/bnk4_41.wav -> raw copy
[DEPACK] Audio/bnk4_42.wav -> raw copy
[DEPACK] Audio/bnk4_43.wav -> raw copy
[DEPACK] Audio/bnk4_44.wav -> raw copy
[DEPACK] Audio/bnk4_45.wav -> raw copy
[DEPACK] Audio/bnk4_46.wav -> raw copy
[DEPACK] Audio/bnk4_47.wav -> raw copy
[DEPACK] Audio/bnk4_48.wav -> raw copy
[DEPACK] Audio/bnk4_49.wav -> raw copy
[DEPACK] Audio/bnk4_4a.wav -> raw copy
[DEPACK] Audio/bnk4_4b.wav -> raw copy
[DEPACK] Audio/bnk4_5.wav -> raw copy
[DEPACK] Audio/bnk4_51.wav -> raw copy
[DEPACK] Audio/bnk4_6.wav -> raw copy
[DEPACK] Audio/bnk4_7.wav -> raw copy
[DEPACK] Audio/bnk4_8.wav -> raw copy
[DEPACK] Audio/bnk4_9.wav -> raw copy
[DEPACK] Audio/bnk4_94.wav -> raw copy
[DEPACK] Audio/bnk4_95.wav -> raw copy
[DEPACK] Audio/bnk4_96.wav -> raw copy
[DEPACK] Audio/bnk4_97.wav -> raw copy
[DEPACK] Audio/bnk4_98.wav -> raw copy
[DEPACK] Audio/bnk4_99.wav -> raw copy
[DEPACK] Audio/bopen.mp3 -> raw copy
[DEPACK] Audio/bud1_1.wav -> raw copy
[DEPACK] Audio/bud1_10.wav -> raw copy
[DEPACK] Audio/bud1_2.wav -> raw copy
[DEPACK] Audio/bud1_3.wav -> raw copy
[DEPACK] Audio/bud1_4.wav -> raw copy
[DEPACK] Audio/bud1_5.wav -> raw copy
[DEPACK] Audio/bud1_9.wav -> raw copy
[DEPACK] Audio/bud2_1.wav -> raw copy
[DEPACK] Audio/bud2_2.wav -> raw copy
[DEPACK] Audio/bud2_3.wav -> raw copy
[DEPACK] Audio/bud2_4.wav -> raw copy
[DEPACK] Audio/bud2_5.wav -> raw copy
[DEPACK] Audio/bud2_6.wav -> raw copy
[DEPACK] Audio/bud2_7.wav -> raw copy
[DEPACK] Audio/bud3_1.wav -> raw copy
[DEPACK] Audio/bud3_1a.wav -> raw copy
[DEPACK] Audio/bud3_1b.wav -> raw copy
[DEPACK] Audio/bud3_1c.wav -> raw copy
[DEPACK] Audio/bud3_2.wav -> raw copy
[DEPACK] Audio/bud3_3.wav -> raw copy
[DEPACK] Audio/bud3_4.wav -> raw copy
[DEPACK] Audio/bud3_5.wav -> raw copy
[DEPACK] Audio/bud3_6.wav -> raw copy
[DEPACK] Audio/bud3_7.wav -> raw copy
[DEPACK] Audio/bud3_8a.wav -> raw copy
[DEPACK] Audio/bud3_8b.wav -> raw copy
[DEPACK] Audio/bud3_8c.wav -> raw copy
[DEPACK] Audio/bud3_9a.wav -> raw copy
[DEPACK] Audio/bud3_9b.wav -> raw copy
[DEPACK] Audio/bud3_9c.wav -> raw copy
[DEPACK] Audio/bud_1.mp3 -> raw copy
[DEPACK] Audio/bud_2.mp3 -> raw copy
[DEPACK] Audio/bud_3.mp3 -> raw copy
[DEPACK] Audio/burg_01.wav -> raw copy
[DEPACK] Audio/burg_02.wav -> raw copy
[DEPACK] Audio/burg_03.wav -> raw copy
[DEPACK] Audio/burg_04.wav -> raw copy
[DEPACK] Audio/burg_05.wav -> raw copy
[DEPACK] Audio/burg_06.wav -> raw copy
[DEPACK] Audio/burg_07.wav -> raw copy
[DEPACK] Audio/burg_08.wav -> raw copy
[DEPACK] Audio/burg_09.wav -> raw copy
[DEPACK] Audio/burg_10.wav -> raw copy
[DEPACK] Audio/burg_11.wav -> raw copy
[DEPACK] Audio/burg_12.wav -> raw copy
[DEPACK] Audio/bust_01.wav -> raw copy
[DEPACK] Audio/bust_02.wav -> raw copy
[DEPACK] Audio/bust_03.wav -> raw copy
[DEPACK] Audio/bust_04.wav -> raw copy
[DEPACK] Audio/bust_05.wav -> raw copy
[DEPACK] Audio/bust_06.wav -> raw copy
[DEPACK] Audio/bust_07.wav -> raw copy
[DEPACK] Audio/bust_08.wav -> raw copy
[DEPACK] Audio/bust_09.wav -> raw copy
[DEPACK] Audio/bust_10.wav -> raw copy
[DEPACK] Audio/bust_11.wav -> raw copy
[DEPACK] Audio/bust_12.wav -> raw copy
[DEPACK] Audio/bust_13.wav -> raw copy
[DEPACK] Audio/bust_14.wav -> raw copy
[DEPACK] Audio/bust_15.wav -> raw copy
[DEPACK] Audio/bust_16.wav -> raw copy
[DEPACK] Audio/bust_17.wav -> raw copy
[DEPACK] Audio/bust_18.wav -> raw copy
[DEPACK] Audio/bust_19.wav -> raw copy
[DEPACK] Audio/bust_20.wav -> raw copy
[DEPACK] Audio/bust_21.wav -> raw copy
[DEPACK] Audio/bust_22.wav -> raw copy
[DEPACK] Audio/bust_23.wav -> raw copy
[DEPACK] Audio/bust_24.wav -> raw copy
[DEPACK] Audio/bust_25.wav -> raw copy
[DEPACK] Audio/bust_26.wav -> raw copy
[DEPACK] Audio/bust_27.wav -> raw copy
[DEPACK] Audio/bust_28.wav -> raw copy
[DEPACK] Audio/cap1_10.wav -> raw copy
[DEPACK] Audio/cap1_11.wav -> raw copy
[DEPACK] Audio/cap1_12.wav -> raw copy
[DEPACK] Audio/cap1_2.wav -> raw copy
[DEPACK] Audio/cap1_3.wav -> raw copy
[DEPACK] Audio/cap1_4.wav -> raw copy
[DEPACK] Audio/cap1_5.wav -> raw copy
[DEPACK] Audio/cap1_6.wav -> raw copy
[DEPACK] Audio/cap1_7.wav -> raw copy
[DEPACK] Audio/cap1_8.wav -> raw copy
[DEPACK] Audio/cap1_9.wav -> raw copy
[DEPACK] Audio/cap_1.mp3 -> raw copy
[DEPACK] Audio/car_1.mp3 -> raw copy
[DEPACK] Audio/cnt1_1.wav -> raw copy
[DEPACK] Audio/cnt1_2.wav -> raw copy
[DEPACK] Audio/cnt1_3.wav -> raw copy
[DEPACK] Audio/cnt1_4.wav -> raw copy
[DEPACK] Audio/cnt1_5.wav -> raw copy
[DEPACK] Audio/cnt2_1.wav -> raw copy
[DEPACK] Audio/cnt2_2.wav -> raw copy
[DEPACK] Audio/cnt2_3.wav -> raw copy
[DEPACK] Audio/cnt2_4.wav -> raw copy
[DEPACK] Audio/cnt_1a.mp3 -> raw copy
[DEPACK] Audio/cnt_1b.mp3 -> raw copy
[DEPACK] Audio/cnt_2.mp3 -> raw copy
[DEPACK] Audio/cok1_1.wav -> raw copy
[DEPACK] Audio/cok1_2.wav -> raw copy
[DEPACK] Audio/cok1_3.wav -> raw copy
[DEPACK] Audio/cok1_4.wav -> raw copy
[DEPACK] Audio/cok1_5.wav -> raw copy
[DEPACK] Audio/cok1_6.wav -> raw copy
[DEPACK] Audio/cok210a.wav -> raw copy
[DEPACK] Audio/cok210b.wav -> raw copy
[DEPACK] Audio/cok210c.wav -> raw copy
[DEPACK] Audio/cok212a.wav -> raw copy
[DEPACK] Audio/cok212b.wav -> raw copy
[DEPACK] Audio/cok2_1.wav -> raw copy
[DEPACK] Audio/cok2_13.wav -> raw copy
[DEPACK] Audio/cok2_14.wav -> raw copy
[DEPACK] Audio/cok2_15.wav -> raw copy
[DEPACK] Audio/cok2_16.wav -> raw copy
[DEPACK] Audio/cok2_2.wav -> raw copy
[DEPACK] Audio/cok2_20.wav -> raw copy
[DEPACK] Audio/cok2_21.wav -> raw copy
[DEPACK] Audio/cok2_3.wav -> raw copy
[DEPACK] Audio/cok2_4.wav -> raw copy
[DEPACK] Audio/cok2_5.wav -> raw copy
[DEPACK] Audio/cok2_6.wav -> raw copy
[DEPACK] Audio/cok2_7a.wav -> raw copy
[DEPACK] Audio/cok2_7b.wav -> raw copy
[DEPACK] Audio/cok2_7c.wav -> raw copy
[DEPACK] Audio/cok2_8a.wav -> raw copy
[DEPACK] Audio/cok2_8b.wav -> raw copy
[DEPACK] Audio/cok2_8c.wav -> raw copy
[DEPACK] Audio/cok2_8d.wav -> raw copy
[DEPACK] Audio/cok2_9.wav -> raw copy
[DEPACK] Audio/cok3_1.wav -> raw copy
[DEPACK] Audio/cok3_2.wav -> raw copy
[DEPACK] Audio/cok3_3.wav -> raw copy
[DEPACK] Audio/cok3_4.wav -> raw copy
[DEPACK] Audio/cok4_1.wav -> raw copy
[DEPACK] Audio/cok4_10.wav -> raw copy
[DEPACK] Audio/cok4_11.wav -> raw copy
[DEPACK] Audio/cok4_12.wav -> raw copy
[DEPACK] Audio/cok4_13.wav -> raw copy
[DEPACK] Audio/cok4_14.wav -> raw copy
[DEPACK] Audio/cok4_15.wav -> raw copy
[DEPACK] Audio/cok4_16.wav -> raw copy
[DEPACK] Audio/cok4_17.wav -> raw copy
[DEPACK] Audio/cok4_18.wav -> raw copy
[DEPACK] Audio/cok4_19.wav -> raw copy
[DEPACK] Audio/cok4_2.wav -> raw copy
[DEPACK] Audio/cok4_20.wav -> raw copy
[DEPACK] Audio/cok4_21.wav -> raw copy
[DEPACK] Audio/cok4_22.wav -> raw copy
[DEPACK] Audio/cok4_23.wav -> raw copy
[DEPACK] Audio/cok4_24.wav -> raw copy
[DEPACK] Audio/cok4_25.wav -> raw copy
[DEPACK] Audio/cok4_26.wav -> raw copy
[DEPACK] Audio/cok4_27.wav -> raw copy
[DEPACK] Audio/cok4_3.wav -> raw copy
[DEPACK] Audio/cok4_4.wav -> raw copy
[DEPACK] Audio/cok4_5.wav -> raw copy
[DEPACK] Audio/cok4_6.wav -> raw copy
[DEPACK] Audio/cok4_7.wav -> raw copy
[DEPACK] Audio/cok4_8.wav -> raw copy
[DEPACK] Audio/cok4_9.wav -> raw copy
[DEPACK] Audio/cok4_9a.wav -> raw copy
[DEPACK] Audio/cok_1.mp3 -> raw copy
[DEPACK] Audio/cok_2a.mp3 -> raw copy
[DEPACK] Audio/cok_2b.mp3 -> raw copy
[DEPACK] Audio/cok_3.mp3 -> raw copy
[DEPACK] Audio/cok_4a.mp3 -> raw copy
[DEPACK] Audio/cok_4a2.mp3 -> raw copy
[DEPACK] Audio/cok_4b.mp3 -> raw copy
[DEPACK] Audio/col1_1.wav -> raw copy
[DEPACK] Audio/col1_2.wav -> raw copy
[DEPACK] Audio/col1_3.wav -> raw copy
[DEPACK] Audio/col1_4.wav -> raw copy
[DEPACK] Audio/col1_5.wav -> raw copy
[DEPACK] Audio/col1_6.wav -> raw copy
[DEPACK] Audio/col1_7.wav -> raw copy
[DEPACK] Audio/col1_8.wav -> raw copy
[DEPACK] Audio/col2_1.wav -> raw copy
[DEPACK] Audio/col2_10.wav -> raw copy
[DEPACK] Audio/col2_11.wav -> raw copy
[DEPACK] Audio/col2_12.wav -> raw copy
[DEPACK] Audio/col2_13.wav -> raw copy
[DEPACK] Audio/col2_14.wav -> raw copy
[DEPACK] Audio/col2_15.wav -> raw copy
[DEPACK] Audio/col2_16.wav -> raw copy
[DEPACK] Audio/col2_2.wav -> raw copy
[DEPACK] Audio/col2_3.wav -> raw copy
[DEPACK] Audio/col2_4.wav -> raw copy
[DEPACK] Audio/col2_5.wav -> raw copy
[DEPACK] Audio/col2_6a.wav -> raw copy
[DEPACK] Audio/col2_7.wav -> raw copy
[DEPACK] Audio/col2_8.wav -> raw copy
[DEPACK] Audio/col2_9.wav -> raw copy
[DEPACK] Audio/col3_1.wav -> raw copy
[DEPACK] Audio/col3_10.wav -> raw copy
[DEPACK] Audio/col3_11.wav -> raw copy
[DEPACK] Audio/col3_12.wav -> raw copy
[DEPACK] Audio/col3_13.wav -> raw copy
[DEPACK] Audio/col3_14.wav -> raw copy
[DEPACK] Audio/col3_15.wav -> raw copy
[DEPACK] Audio/col3_16.wav -> raw copy
[DEPACK] Audio/col3_17.wav -> raw copy
[DEPACK] Audio/col3_18.wav -> raw copy
[DEPACK] Audio/col3_19.wav -> raw copy
[DEPACK] Audio/col3_2.wav -> raw copy
[DEPACK] Audio/col3_20.wav -> raw copy
[DEPACK] Audio/col3_21.wav -> raw copy
[DEPACK] Audio/col3_23.wav -> raw copy
[DEPACK] Audio/col3_24.wav -> raw copy
[DEPACK] Audio/col3_25.wav -> raw copy
[DEPACK] Audio/col3_2a.wav -> raw copy
[DEPACK] Audio/col3_2b.wav -> raw copy
[DEPACK] Audio/col3_3.wav -> raw copy
[DEPACK] Audio/col3_4.wav -> raw copy
[DEPACK] Audio/col3_5.wav -> raw copy
[DEPACK] Audio/col3_6.wav -> raw copy
[DEPACK] Audio/col3_7.wav -> raw copy
[DEPACK] Audio/col3_8.wav -> raw copy
[DEPACK] Audio/col3_9.wav -> raw copy
[DEPACK] Audio/col4_1.wav -> raw copy
[DEPACK] Audio/col4_10.wav -> raw copy
[DEPACK] Audio/col4_11.wav -> raw copy
[DEPACK] Audio/col4_12.wav -> raw copy
[DEPACK] Audio/col4_13.wav -> raw copy
[DEPACK] Audio/col4_14.wav -> raw copy
[DEPACK] Audio/col4_15.wav -> raw copy
[DEPACK] Audio/col4_16.wav -> raw copy
[DEPACK] Audio/col4_17.wav -> raw copy
[DEPACK] Audio/col4_18.wav -> raw copy
[DEPACK] Audio/col4_19.wav -> raw copy
[DEPACK] Audio/col4_2.wav -> raw copy
[DEPACK] Audio/col4_20.wav -> raw copy
[DEPACK] Audio/col4_21.wav -> raw copy
[DEPACK] Audio/col4_22.wav -> raw copy
[DEPACK] Audio/col4_23.wav -> raw copy
[DEPACK] Audio/col4_24.wav -> raw copy
[DEPACK] Audio/col4_25.wav -> raw copy
[DEPACK] Audio/col4_26.wav -> raw copy
[DEPACK] Audio/col4_3.wav -> raw copy
[DEPACK] Audio/col4_4.wav -> raw copy
[DEPACK] Audio/col4_5.wav -> raw copy
[DEPACK] Audio/col4_6.wav -> raw copy
[DEPACK] Audio/col4_7.wav -> raw copy
[DEPACK] Audio/col4_8.wav -> raw copy
[DEPACK] Audio/col4_9.wav -> raw copy
[DEPACK] Audio/col5_1.wav -> raw copy
[DEPACK] Audio/col5_10.wav -> raw copy
[DEPACK] Audio/col5_11.wav -> raw copy
[DEPACK] Audio/col5_12.wav -> raw copy
[DEPACK] Audio/col5_13.wav -> raw copy
[DEPACK] Audio/col5_14.wav -> raw copy
[DEPACK] Audio/col5_15.wav -> raw copy
[DEPACK] Audio/col5_16.wav -> raw copy
[DEPACK] Audio/col5_17.wav -> raw copy
[DEPACK] Audio/col5_18.wav -> raw copy
[DEPACK] Audio/col5_19.wav -> raw copy
[DEPACK] Audio/col5_2.wav -> raw copy
[DEPACK] Audio/col5_20.wav -> raw copy
[DEPACK] Audio/col5_21.wav -> raw copy
[DEPACK] Audio/col5_22.wav -> raw copy
[DEPACK] Audio/col5_3.wav -> raw copy
[DEPACK] Audio/col5_4.wav -> raw copy
[DEPACK] Audio/col5_5.wav -> raw copy
[DEPACK] Audio/col5_6.wav -> raw copy
[DEPACK] Audio/col5_7.wav -> raw copy
[DEPACK] Audio/col5_8.wav -> raw copy
[DEPACK] Audio/col5_9.wav -> raw copy
[DEPACK] Audio/col_1.mp3 -> raw copy
[DEPACK] Audio/col_2.mp3 -> raw copy
[DEPACK] Audio/col_3a.mp3 -> raw copy
[DEPACK] Audio/col_4a.mp3 -> raw copy
[DEPACK] Audio/col_5a.mp3 -> raw copy
[DEPACK] Audio/col_5b.mp3 -> raw copy
[DEPACK] Audio/crust01.wav -> raw copy
[DEPACK] Audio/crust02.wav -> raw copy
[DEPACK] Audio/crust03.wav -> raw copy
[DEPACK] Audio/crust04.wav -> raw copy
[DEPACK] Audio/crust05.wav -> raw copy
[DEPACK] Audio/crust06.wav -> raw copy
[DEPACK] Audio/crust07.wav -> raw copy
[DEPACK] Audio/crust08.wav -> raw copy
[DEPACK] Audio/crust09.wav -> raw copy
[DEPACK] Audio/cub1_1.wav -> raw copy
[DEPACK] Audio/cub1_10.wav -> raw copy
[DEPACK] Audio/cub1_2.wav -> raw copy
[DEPACK] Audio/cub1_3.wav -> raw copy
[DEPACK] Audio/cub1_4.wav -> raw copy
[DEPACK] Audio/cub1_5.wav -> raw copy
[DEPACK] Audio/cub1_6.wav -> raw copy
[DEPACK] Audio/cub1_7.wav -> raw copy
[DEPACK] Audio/cub1_8.wav -> raw copy
[DEPACK] Audio/cub1_9.wav -> raw copy
[DEPACK] Audio/cub2_1.wav -> raw copy
[DEPACK] Audio/cub2_10.wav -> raw copy
[DEPACK] Audio/cub2_11.wav -> raw copy
[DEPACK] Audio/cub2_2.wav -> raw copy
[DEPACK] Audio/cub2_3a.wav -> raw copy
[DEPACK] Audio/cub2_3b.wav -> raw copy
[DEPACK] Audio/cub2_3c.wav -> raw copy
[DEPACK] Audio/cub2_4a.wav -> raw copy
[DEPACK] Audio/cub2_5.wav -> raw copy
[DEPACK] Audio/cub2_6.wav -> raw copy
[DEPACK] Audio/cub2_7.wav -> raw copy
[DEPACK] Audio/cub2_8.wav -> raw copy
[DEPACK] Audio/cub2_9.wav -> raw copy
[DEPACK] Audio/cub3_1.wav -> raw copy
[DEPACK] Audio/cub3_2.wav -> raw copy
[DEPACK] Audio/cub3_3.wav -> raw copy
[DEPACK] Audio/cub3_4.wav -> raw copy
[DEPACK] Audio/cub4_1.wav -> raw copy
[DEPACK] Audio/cub4_10.wav -> raw copy
[DEPACK] Audio/cub4_11.wav -> raw copy
[DEPACK] Audio/cub4_12.wav -> raw copy
[DEPACK] Audio/cub4_13.wav -> raw copy
[DEPACK] Audio/cub4_14.wav -> raw copy
[DEPACK] Audio/cub4_15.wav -> raw copy
[DEPACK] Audio/cub4_16.wav -> raw copy
[DEPACK] Audio/cub4_2.wav -> raw copy
[DEPACK] Audio/cub4_3.wav -> raw copy
[DEPACK] Audio/cub4_4.wav -> raw copy
[DEPACK] Audio/cub4_5.wav -> raw copy
[DEPACK] Audio/cub4_5a.wav -> raw copy
[DEPACK] Audio/cub4_6.wav -> raw copy
[DEPACK] Audio/cub4_7.wav -> raw copy
[DEPACK] Audio/cub4_8.wav -> raw copy
[DEPACK] Audio/cub4_9.wav -> raw copy
[DEPACK] Audio/cub_1.mp3 -> raw copy
[DEPACK] Audio/cub_2.mp3 -> raw copy
[DEPACK] Audio/cub_3.mp3 -> raw copy
[DEPACK] Audio/cub_4.mp3 -> raw copy
[DEPACK] Audio/drug_1.mp3 -> raw copy
[DEPACK] Audio/fin.mp3 -> raw copy
[DEPACK] Audio/fin2.mp3 -> raw copy
[DEPACK] Audio/fin_10.wav -> raw copy
[DEPACK] Audio/fin_11a.wav -> raw copy
[DEPACK] Audio/fin_11b.wav -> raw copy
[DEPACK] Audio/fin_12a.wav -> raw copy
[DEPACK] Audio/fin_12b.wav -> raw copy
[DEPACK] Audio/fin_12c.wav -> raw copy
[DEPACK] Audio/fin_13.wav -> raw copy
[DEPACK] Audio/fin_1a.wav -> raw copy
[DEPACK] Audio/fin_1b.wav -> raw copy
[DEPACK] Audio/fin_1c.wav -> raw copy
[DEPACK] Audio/fin_2b.wav -> raw copy
[DEPACK] Audio/fin_2c.wav -> raw copy
[DEPACK] Audio/fin_3.wav -> raw copy
[DEPACK] Audio/fin_4.wav -> raw copy
[DEPACK] Audio/fin_5.wav -> raw copy
[DEPACK] Audio/fin_6.wav -> raw copy
[DEPACK] Audio/finale.mp3 -> raw copy
[DEPACK] Audio/finkill.wav -> raw copy
[DEPACK] Audio/fud_01.wav -> raw copy
[DEPACK] Audio/fud_02.wav -> raw copy
[DEPACK] Audio/fud_03.wav -> raw copy
[DEPACK] Audio/fud_04.wav -> raw copy
[DEPACK] Audio/fud_05.wav -> raw copy
[DEPACK] Audio/fud_06.wav -> raw copy
[DEPACK] Audio/fud_07.wav -> raw copy
[DEPACK] Audio/fud_08.wav -> raw copy
[DEPACK] Audio/fud_09.wav -> raw copy
[DEPACK] Audio/fud_10.wav -> raw copy
[DEPACK] Audio/fud_11.wav -> raw copy
[DEPACK] Audio/fud_12.wav -> raw copy
[DEPACK] Audio/fud_13.wav -> raw copy
[DEPACK] Audio/fud_14.wav -> raw copy
[DEPACK] Audio/fud_15.wav -> raw copy
[DEPACK] Audio/fud_16.wav -> raw copy
[DEPACK] Audio/fud_17.wav -> raw copy
[DEPACK] Audio/fud_18.wav -> raw copy
[DEPACK] Audio/fud_19.wav -> raw copy
[DEPACK] Audio/fud_20.wav -> raw copy
[DEPACK] Audio/gimme01.wav -> raw copy
[DEPACK] Audio/gimme02.wav -> raw copy
[DEPACK] Audio/gimme03.wav -> raw copy
[DEPACK] Audio/gimme04.wav -> raw copy
[DEPACK] Audio/gimme05.wav -> raw copy
[DEPACK] Audio/gimme06.wav -> raw copy
[DEPACK] Audio/gimme07.wav -> raw copy
[DEPACK] Audio/gimme08.wav -> raw copy
[DEPACK] Audio/gimme09.wav -> raw copy
[DEPACK] Audio/gimme10.wav -> raw copy
[DEPACK] Audio/gimme11.wav -> raw copy
[DEPACK] Audio/gimme12.wav -> raw copy
[DEPACK] Audio/gimme13.wav -> raw copy
[DEPACK] Audio/gimme14.wav -> raw copy
[DEPACK] Audio/gimme15.wav -> raw copy
[DEPACK] Audio/golf_1.wav -> raw copy
[DEPACK] Audio/golf_2.wav -> raw copy
[DEPACK] Audio/golf_3.wav -> raw copy
[DEPACK] Audio/hat_1.mp3 -> raw copy
[DEPACK] Audio/hat_1a.wav -> raw copy
[DEPACK] Audio/hat_2.mp3 -> raw copy
[DEPACK] Audio/hat_3.mp3 -> raw copy
[DEPACK] Audio/hot1.wav -> raw copy
[DEPACK] Audio/hot10.wav -> raw copy
[DEPACK] Audio/hot11.wav -> raw copy
[DEPACK] Audio/hot12.wav -> raw copy
[DEPACK] Audio/hot13.wav -> raw copy
[DEPACK] Audio/hot14.wav -> raw copy
[DEPACK] Audio/hot15.wav -> raw copy
[DEPACK] Audio/hot2.wav -> raw copy
[DEPACK] Audio/hot3.wav -> raw copy
[DEPACK] Audio/hot4.wav -> raw copy
[DEPACK] Audio/hot5.wav -> raw copy
[DEPACK] Audio/hot6.wav -> raw copy
[DEPACK] Audio/hot7.wav -> raw copy
[DEPACK] Audio/hot8.wav -> raw copy
[DEPACK] Audio/hot9.wav -> raw copy
[DEPACK] Audio/ice_1.mp3 -> raw copy
[DEPACK] Audio/int_a.mp3 -> raw copy
[DEPACK] Audio/int_b.mp3 -> raw copy
[DEPACK] Audio/int_d.mp3 -> raw copy
[DEPACK] Audio/int_m.mp3 -> raw copy
[DEPACK] Audio/intro1.wav -> raw copy
[DEPACK] Audio/intro2.wav -> raw copy
[DEPACK] Audio/intro3.wav -> raw copy
[DEPACK] Audio/intro4.wav -> raw copy
[DEPACK] Audio/job1_1b.wav -> raw copy
[DEPACK] Audio/job1_1c.wav -> raw copy
[DEPACK] Audio/job1_1d.wav -> raw copy
[DEPACK] Audio/job2_1b.wav -> raw copy
[DEPACK] Audio/job2_2.wav -> raw copy
[DEPACK] Audio/job2_3.wav -> raw copy
[DEPACK] Audio/job2_4.wav -> raw copy
[DEPACK] Audio/job2_5.wav -> raw copy
[DEPACK] Audio/job2_6.wav -> raw copy
[DEPACK] Audio/job2_7.wav -> raw copy
[DEPACK] Audio/job2_8.wav -> raw copy
[DEPACK] Audio/job2_9.wav -> raw copy
[DEPACK] Audio/job3_1.wav -> raw copy
[DEPACK] Audio/job3_2.wav -> raw copy
[DEPACK] Audio/job3_3.wav -> raw copy
[DEPACK] Audio/job4_1.wav -> raw copy
[DEPACK] Audio/job4_2.wav -> raw copy
[DEPACK] Audio/job4_3.wav -> raw copy
[DEPACK] Audio/job5_1.wav -> raw copy
[DEPACK] Audio/job5_2.wav -> raw copy
[DEPACK] Audio/job5_3.wav -> raw copy
[DEPACK] Audio/lanamu1.wav -> raw copy
[DEPACK] Audio/lanamu2.wav -> raw copy
[DEPACK] Audio/lanstp1.wav -> raw copy
[DEPACK] Audio/lanstp2.wav -> raw copy
[DEPACK] Audio/law1_1.wav -> raw copy
[DEPACK] Audio/law1_10.wav -> raw copy
[DEPACK] Audio/law1_2.wav -> raw copy
[DEPACK] Audio/law1_3.wav -> raw copy
[DEPACK] Audio/law1_4.wav -> raw copy
[DEPACK] Audio/law1_5.wav -> raw copy
[DEPACK] Audio/law1_6.wav -> raw copy
[DEPACK] Audio/law1_7.wav -> raw copy
[DEPACK] Audio/law1_8.wav -> raw copy
[DEPACK] Audio/law1_9.wav -> raw copy
[DEPACK] Audio/law2_1.wav -> raw copy
[DEPACK] Audio/law2_10.wav -> raw copy
[DEPACK] Audio/law2_2.wav -> raw copy
[DEPACK] Audio/law2_3.wav -> raw copy
[DEPACK] Audio/law2_4.wav -> raw copy
[DEPACK] Audio/law2_5.wav -> raw copy
[DEPACK] Audio/law2_6.wav -> raw copy
[DEPACK] Audio/law2_7.wav -> raw copy
[DEPACK] Audio/law2_8.wav -> raw copy
[DEPACK] Audio/law2_9.wav -> raw copy
[DEPACK] Audio/law3_1.wav -> raw copy
[DEPACK] Audio/law3_10.wav -> raw copy
[DEPACK] Audio/law3_11.wav -> raw copy
[DEPACK] Audio/law3_12.wav -> raw copy
[DEPACK] Audio/law3_13.wav -> raw copy
[DEPACK] Audio/law3_14.wav -> raw copy
[DEPACK] Audio/law3_16.wav -> raw copy
[DEPACK] Audio/law3_17.wav -> raw copy
[DEPACK] Audio/law3_18.wav -> raw copy
[DEPACK] Audio/law3_19.wav -> raw copy
[DEPACK] Audio/law3_2.wav -> raw copy
[DEPACK] Audio/law3_20.wav -> raw copy
[DEPACK] Audio/law3_21.wav -> raw copy
[DEPACK] Audio/law3_22.wav -> raw copy
[DEPACK] Audio/law3_23.wav -> raw copy
[DEPACK] Audio/law3_24.wav -> raw copy
[DEPACK] Audio/law3_25.wav -> raw copy
[DEPACK] Audio/law3_3.wav -> raw copy
[DEPACK] Audio/law3_4.wav -> raw copy
[DEPACK] Audio/law3_5.wav -> raw copy
[DEPACK] Audio/law3_6.wav -> raw copy
[DEPACK] Audio/law4_10.wav -> raw copy
[DEPACK] Audio/law4_1a.wav -> raw copy
[DEPACK] Audio/law4_1b.wav -> raw copy
[DEPACK] Audio/law4_1c.wav -> raw copy
[DEPACK] Audio/law4_1d.wav -> raw copy
[DEPACK] Audio/law4_3.wav -> raw copy
[DEPACK] Audio/law4_4.wav -> raw copy
[DEPACK] Audio/law4_5.wav -> raw copy
[DEPACK] Audio/law4_6.wav -> raw copy
[DEPACK] Audio/law4_7.wav -> raw copy
[DEPACK] Audio/law4_8.wav -> raw copy
[DEPACK] Audio/law4_9.wav -> raw copy
[DEPACK] Audio/law_1a.mp3 -> raw copy
[DEPACK] Audio/law_1b.mp3 -> raw copy
[DEPACK] Audio/law_2a.mp3 -> raw copy
[DEPACK] Audio/law_2b.mp3 -> raw copy
[DEPACK] Audio/law_2c.mp3 -> raw copy
[DEPACK] Audio/law_3.mp3 -> raw copy
[DEPACK] Audio/law_4.mp3 -> raw copy
[DEPACK] Audio/merc_39.wav -> raw copy
[DEPACK] Audio/miscom.mp3 -> raw copy
[DEPACK] Audio/mob_01a.wav -> raw copy
[DEPACK] Audio/mob_01b.wav -> raw copy
[DEPACK] Audio/mob_01c.wav -> raw copy
[DEPACK] Audio/mob_02a.wav -> raw copy
[DEPACK] Audio/mob_02b.wav -> raw copy
[DEPACK] Audio/mob_02c.wav -> raw copy
[DEPACK] Audio/mob_03a.wav -> raw copy
[DEPACK] Audio/mob_03b.wav -> raw copy
[DEPACK] Audio/mob_03c.wav -> raw copy
[DEPACK] Audio/mob_03d.wav -> raw copy
[DEPACK] Audio/mob_03e.wav -> raw copy
[DEPACK] Audio/mob_04a.wav -> raw copy
[DEPACK] Audio/mob_04b.wav -> raw copy
[DEPACK] Audio/mob_04c.wav -> raw copy
[DEPACK] Audio/mob_04d.wav -> raw copy
[DEPACK] Audio/mob_05a.wav -> raw copy
[DEPACK] Audio/mob_05b.wav -> raw copy
[DEPACK] Audio/mob_05c.wav -> raw copy
[DEPACK] Audio/mob_05d.wav -> raw copy
[DEPACK] Audio/mob_06a.wav -> raw copy
[DEPACK] Audio/mob_06b.wav -> raw copy
[DEPACK] Audio/mob_06c.wav -> raw copy
[DEPACK] Audio/mob_07a.wav -> raw copy
[DEPACK] Audio/mob_07b.wav -> raw copy
[DEPACK] Audio/mob_08a.wav -> raw copy
[DEPACK] Audio/mob_08b.wav -> raw copy
[DEPACK] Audio/mob_08c.wav -> raw copy
[DEPACK] Audio/mob_08d.wav -> raw copy
[DEPACK] Audio/mob_08e.wav -> raw copy
[DEPACK] Audio/mob_08f.wav -> raw copy
[DEPACK] Audio/mob_08g.wav -> raw copy
[DEPACK] Audio/mob_09a.wav -> raw copy
[DEPACK] Audio/mob_09b.wav -> raw copy
[DEPACK] Audio/mob_09c.wav -> raw copy
[DEPACK] Audio/mob_09d.wav -> raw copy
[DEPACK] Audio/mob_09e.wav -> raw copy
[DEPACK] Audio/mob_09f.wav -> raw copy
[DEPACK] Audio/mob_10a.wav -> raw copy
[DEPACK] Audio/mob_10b.wav -> raw copy
[DEPACK] Audio/mob_10c.wav -> raw copy
[DEPACK] Audio/mob_10d.wav -> raw copy
[DEPACK] Audio/mob_10e.wav -> raw copy
[DEPACK] Audio/mob_11a.wav -> raw copy
[DEPACK] Audio/mob_11b.wav -> raw copy
[DEPACK] Audio/mob_11c.wav -> raw copy
[DEPACK] Audio/mob_11d.wav -> raw copy
[DEPACK] Audio/mob_11e.wav -> raw copy
[DEPACK] Audio/mob_11f.wav -> raw copy
[DEPACK] Audio/mob_14a.wav -> raw copy
[DEPACK] Audio/mob_14b.wav -> raw copy
[DEPACK] Audio/mob_14c.wav -> raw copy
[DEPACK] Audio/mob_14d.wav -> raw copy
[DEPACK] Audio/mob_14e.wav -> raw copy
[DEPACK] Audio/mob_14f.wav -> raw copy
[DEPACK] Audio/mob_14g.wav -> raw copy
[DEPACK] Audio/mob_14h.wav -> raw copy
[DEPACK] Audio/mob_16a.wav -> raw copy
[DEPACK] Audio/mob_16b.wav -> raw copy
[DEPACK] Audio/mob_16c.wav -> raw copy
[DEPACK] Audio/mob_16d.wav -> raw copy
[DEPACK] Audio/mob_16e.wav -> raw copy
[DEPACK] Audio/mob_16f.wav -> raw copy
[DEPACK] Audio/mob_16g.wav -> raw copy
[DEPACK] Audio/mob_17a.wav -> raw copy
[DEPACK] Audio/mob_17b.wav -> raw copy
[DEPACK] Audio/mob_17c.wav -> raw copy
[DEPACK] Audio/mob_17d.wav -> raw copy
[DEPACK] Audio/mob_17e.wav -> raw copy
[DEPACK] Audio/mob_17g.wav -> raw copy
[DEPACK] Audio/mob_17h.wav -> raw copy
[DEPACK] Audio/mob_17i.wav -> raw copy
[DEPACK] Audio/mob_17j.wav -> raw copy
[DEPACK] Audio/mob_17k.wav -> raw copy
[DEPACK] Audio/mob_17l.wav -> raw copy
[DEPACK] Audio/mob_18a.wav -> raw copy
[DEPACK] Audio/mob_18b.wav -> raw copy
[DEPACK] Audio/mob_18c.wav -> raw copy
[DEPACK] Audio/mob_18d.wav -> raw copy
[DEPACK] Audio/mob_18e.wav -> raw copy
[DEPACK] Audio/mob_18f.wav -> raw copy
[DEPACK] Audio/mob_18g.wav -> raw copy
[DEPACK] Audio/mob_20a.wav -> raw copy
[DEPACK] Audio/mob_20b.wav -> raw copy
[DEPACK] Audio/mob_20c.wav -> raw copy
[DEPACK] Audio/mob_20d.wav -> raw copy
[DEPACK] Audio/mob_20e.wav -> raw copy
[DEPACK] Audio/mob_24a.wav -> raw copy
[DEPACK] Audio/mob_24b.wav -> raw copy
[DEPACK] Audio/mob_24c.wav -> raw copy
[DEPACK] Audio/mob_24d.wav -> raw copy
[DEPACK] Audio/mob_24e.wav -> raw copy
[DEPACK] Audio/mob_24f.wav -> raw copy
[DEPACK] Audio/mob_24g.wav -> raw copy
[DEPACK] Audio/mob_24h.wav -> raw copy
[DEPACK] Audio/mob_25a.wav -> raw copy
[DEPACK] Audio/mob_25b.wav -> raw copy
[DEPACK] Audio/mob_25c.wav -> raw copy
[DEPACK] Audio/mob_25d.wav -> raw copy
[DEPACK] Audio/mob_26a.wav -> raw copy
[DEPACK] Audio/mob_26b.wav -> raw copy
[DEPACK] Audio/mob_26c.wav -> raw copy
[DEPACK] Audio/mob_26d.wav -> raw copy
[DEPACK] Audio/mob_26e.wav -> raw copy
[DEPACK] Audio/mob_29a.wav -> raw copy
[DEPACK] Audio/mob_29b.wav -> raw copy
[DEPACK] Audio/mob_29c.wav -> raw copy
[DEPACK] Audio/mob_29d.wav -> raw copy
[DEPACK] Audio/mob_29e.wav -> raw copy
[DEPACK] Audio/mob_29f.wav -> raw copy
[DEPACK] Audio/mob_29g.wav -> raw copy
[DEPACK] Audio/mob_30a.wav -> raw copy
[DEPACK] Audio/mob_30b.wav -> raw copy
[DEPACK] Audio/mob_30c.wav -> raw copy
[DEPACK] Audio/mob_30d.wav -> raw copy
[DEPACK] Audio/mob_30e.wav -> raw copy
[DEPACK] Audio/mob_30f.wav -> raw copy
[DEPACK] Audio/mob_33a.wav -> raw copy
[DEPACK] Audio/mob_33b.wav -> raw copy
[DEPACK] Audio/mob_33c.wav -> raw copy
[DEPACK] Audio/mob_33d.wav -> raw copy
[DEPACK] Audio/mob_34a.wav -> raw copy
[DEPACK] Audio/mob_34b.wav -> raw copy
[DEPACK] Audio/mob_34c.wav -> raw copy
[DEPACK] Audio/mob_34d.wav -> raw copy
[DEPACK] Audio/mob_35a.wav -> raw copy
[DEPACK] Audio/mob_35b.wav -> raw copy
[DEPACK] Audio/mob_35c.wav -> raw copy
[DEPACK] Audio/mob_35d.wav -> raw copy
[DEPACK] Audio/mob_36a.wav -> raw copy
[DEPACK] Audio/mob_36b.wav -> raw copy
[DEPACK] Audio/mob_36c.wav -> raw copy
[DEPACK] Audio/mob_40a.wav -> raw copy
[DEPACK] Audio/mob_40b.wav -> raw copy
[DEPACK] Audio/mob_40c.wav -> raw copy
[DEPACK] Audio/mob_40d.wav -> raw copy
[DEPACK] Audio/mob_40e.wav -> raw copy
[DEPACK] Audio/mob_40f.wav -> raw copy
[DEPACK] Audio/mob_40g.wav -> raw copy
[DEPACK] Audio/mob_40h.wav -> raw copy
[DEPACK] Audio/mob_40i.wav -> raw copy
[DEPACK] Audio/mob_41a.wav -> raw copy
[DEPACK] Audio/mob_41b.wav -> raw copy
[DEPACK] Audio/mob_41c.wav -> raw copy
[DEPACK] Audio/mob_41d.wav -> raw copy
[DEPACK] Audio/mob_41e.wav -> raw copy
[DEPACK] Audio/mob_41f.wav -> raw copy
[DEPACK] Audio/mob_41g.wav -> raw copy
[DEPACK] Audio/mob_41h.wav -> raw copy
[DEPACK] Audio/mob_42a.wav -> raw copy
[DEPACK] Audio/mob_42b.wav -> raw copy
[DEPACK] Audio/mob_42c.wav -> raw copy
[DEPACK] Audio/mob_42d.wav -> raw copy
[DEPACK] Audio/mob_42e.wav -> raw copy
[DEPACK] Audio/mob_43a.wav -> raw copy
[DEPACK] Audio/mob_43b.wav -> raw copy
[DEPACK] Audio/mob_43c.wav -> raw copy
[DEPACK] Audio/mob_43d.wav -> raw copy
[DEPACK] Audio/mob_43e.wav -> raw copy
[DEPACK] Audio/mob_43f.wav -> raw copy
[DEPACK] Audio/mob_43g.wav -> raw copy
[DEPACK] Audio/mob_43h.wav -> raw copy
[DEPACK] Audio/mob_45a.wav -> raw copy
[DEPACK] Audio/mob_45b.wav -> raw copy
[DEPACK] Audio/mob_45c.wav -> raw copy
[DEPACK] Audio/mob_45d.wav -> raw copy
[DEPACK] Audio/mob_45e.wav -> raw copy
[DEPACK] Audio/mob_45f.wav -> raw copy
[DEPACK] Audio/mob_45g.wav -> raw copy
[DEPACK] Audio/mob_45h.wav -> raw copy
[DEPACK] Audio/mob_45i.wav -> raw copy
[DEPACK] Audio/mob_45j.wav -> raw copy
[DEPACK] Audio/mob_45k.wav -> raw copy
[DEPACK] Audio/mob_45l.wav -> raw copy
[DEPACK] Audio/mob_45m.wav -> raw copy
[DEPACK] Audio/mob_45n.wav -> raw copy
[DEPACK] Audio/mob_46a.wav -> raw copy
[DEPACK] Audio/mob_46b.wav -> raw copy
[DEPACK] Audio/mob_46c.wav -> raw copy
[DEPACK] Audio/mob_46d.wav -> raw copy
[DEPACK] Audio/mob_46e.wav -> raw copy
[DEPACK] Audio/mob_46f.wav -> raw copy
[DEPACK] Audio/mob_46g.wav -> raw copy
[DEPACK] Audio/mob_46h.wav -> raw copy
[DEPACK] Audio/mob_47a.wav -> raw copy
[DEPACK] Audio/mob_52C.wav -> raw copy
[DEPACK] Audio/mob_52a.wav -> raw copy
[DEPACK] Audio/mob_52b.wav -> raw copy
[DEPACK] Audio/mob_52d.wav -> raw copy
[DEPACK] Audio/mob_52e.wav -> raw copy
[DEPACK] Audio/mob_52f.wav -> raw copy
[DEPACK] Audio/mob_52g.wav -> raw copy
[DEPACK] Audio/mob_52h.wav -> raw copy
[DEPACK] Audio/mob_54a.wav -> raw copy
[DEPACK] Audio/mob_54b.wav -> raw copy
[DEPACK] Audio/mob_54c.wav -> raw copy
[DEPACK] Audio/mob_54d.wav -> raw copy
[DEPACK] Audio/mob_54e.wav -> raw copy
[DEPACK] Audio/mob_55a.wav -> raw copy
[DEPACK] Audio/mob_55b.wav -> raw copy
[DEPACK] Audio/mob_55c.wav -> raw copy
[DEPACK] Audio/mob_55d.wav -> raw copy
[DEPACK] Audio/mob_55e.wav -> raw copy
[DEPACK] Audio/mob_55f.wav -> raw copy
[DEPACK] Audio/mob_56a.wav -> raw copy
[DEPACK] Audio/mob_56b.wav -> raw copy
[DEPACK] Audio/mob_56c.wav -> raw copy
[DEPACK] Audio/mob_56d.wav -> raw copy
[DEPACK] Audio/mob_56e.wav -> raw copy
[DEPACK] Audio/mob_56f.wav -> raw copy
[DEPACK] Audio/mob_57a.wav -> raw copy
[DEPACK] Audio/mob_57b.wav -> raw copy
[DEPACK] Audio/mob_57c.wav -> raw copy
[DEPACK] Audio/mob_57d.wav -> raw copy
[DEPACK] Audio/mob_57e.wav -> raw copy
[DEPACK] Audio/mob_58a.wav -> raw copy
[DEPACK] Audio/mob_58b.wav -> raw copy
[DEPACK] Audio/mob_58c.wav -> raw copy
[DEPACK] Audio/mob_58d.wav -> raw copy
[DEPACK] Audio/mob_58e.wav -> raw copy
[DEPACK] Audio/mob_58f.wav -> raw copy
[DEPACK] Audio/mob_58g.wav -> raw copy
[DEPACK] Audio/mob_61a.wav -> raw copy
[DEPACK] Audio/mob_61b.wav -> raw copy
[DEPACK] Audio/mob_62a.wav -> raw copy
[DEPACK] Audio/mob_62b.wav -> raw copy
[DEPACK] Audio/mob_62c.wav -> raw copy
[DEPACK] Audio/mob_62d.wav -> raw copy
[DEPACK] Audio/mob_63a.wav -> raw copy
[DEPACK] Audio/mob_63b.wav -> raw copy
[DEPACK] Audio/mob_63c.wav -> raw copy
[DEPACK] Audio/mob_63d.wav -> raw copy
[DEPACK] Audio/mob_63e.wav -> raw copy
[DEPACK] Audio/mob_63f.wav -> raw copy
[DEPACK] Audio/mob_63g.wav -> raw copy
[DEPACK] Audio/mob_63h.wav -> raw copy
[DEPACK] Audio/mob_63i.wav -> raw copy
[DEPACK] Audio/mob_63j.wav -> raw copy
[DEPACK] Audio/mob_66a.wav -> raw copy
[DEPACK] Audio/mob_66b.wav -> raw copy
[DEPACK] Audio/mob_68a.wav -> raw copy
[DEPACK] Audio/mob_68b.wav -> raw copy
[DEPACK] Audio/mob_68c.wav -> raw copy
[DEPACK] Audio/mob_68d.wav -> raw copy
[DEPACK] Audio/mob_70a.wav -> raw copy
[DEPACK] Audio/mob_70b.wav -> raw copy
[DEPACK] Audio/mob_71a.wav -> raw copy
[DEPACK] Audio/mob_71b.wav -> raw copy
[DEPACK] Audio/mob_71c.wav -> raw copy
[DEPACK] Audio/mob_71d.wav -> raw copy
[DEPACK] Audio/mob_71e.wav -> raw copy
[DEPACK] Audio/mob_71f.wav -> raw copy
[DEPACK] Audio/mob_71g.wav -> raw copy
[DEPACK] Audio/mob_71h.wav -> raw copy
[DEPACK] Audio/mob_71i.wav -> raw copy
[DEPACK] Audio/mob_71j.wav -> raw copy
[DEPACK] Audio/mob_71k.wav -> raw copy
[DEPACK] Audio/mob_71l.wav -> raw copy
[DEPACK] Audio/mob_71m.wav -> raw copy
[DEPACK] Audio/mob_71n.wav -> raw copy
[DEPACK] Audio/mob_72a.wav -> raw copy
[DEPACK] Audio/mob_72b.wav -> raw copy
[DEPACK] Audio/mob_72c.wav -> raw copy
[DEPACK] Audio/mob_72d.wav -> raw copy
[DEPACK] Audio/mob_72e.wav -> raw copy
[DEPACK] Audio/mob_72f.wav -> raw copy
[DEPACK] Audio/mob_72g.wav -> raw copy
[DEPACK] Audio/mob_73a.wav -> raw copy
[DEPACK] Audio/mob_73c.wav -> raw copy
[DEPACK] Audio/mob_73d.wav -> raw copy
[DEPACK] Audio/mob_73f.wav -> raw copy
[DEPACK] Audio/mob_73g.wav -> raw copy
[DEPACK] Audio/mob_73i.wav -> raw copy
[DEPACK] Audio/mob_95a.wav -> raw copy
[DEPACK] Audio/mob_96a.wav -> raw copy
[DEPACK] Audio/mob_98a.wav -> raw copy
[DEPACK] Audio/mob_99a.wav -> raw copy
[DEPACK] Audio/mono10.wav -> raw copy
[DEPACK] Audio/mono11.wav -> raw copy
[DEPACK] Audio/mono12.wav -> raw copy
[DEPACK] Audio/mono13.wav -> raw copy
[DEPACK] Audio/mono14.wav -> raw copy
[DEPACK] Audio/mono15.wav -> raw copy
[DEPACK] Audio/mono16.wav -> raw copy
[DEPACK] Audio/mono_1.wav -> raw copy
[DEPACK] Audio/mono_2.wav -> raw copy
[DEPACK] Audio/mono_3.wav -> raw copy
[DEPACK] Audio/mono_4.wav -> raw copy
[DEPACK] Audio/mono_5.wav -> raw copy
[DEPACK] Audio/mono_6.wav -> raw copy
[DEPACK] Audio/mono_7.wav -> raw copy
[DEPACK] Audio/mono_8.wav -> raw copy
[DEPACK] Audio/mono_9.wav -> raw copy
[DEPACK] Audio/pager.wav -> raw copy
[DEPACK] Audio/phil1_2.wav -> raw copy
[DEPACK] Audio/phil1_3.wav -> raw copy
[DEPACK] Audio/phil210.wav -> raw copy
[DEPACK] Audio/phil2_1.wav -> raw copy
[DEPACK] Audio/phil2_2.wav -> raw copy
[DEPACK] Audio/phil2_3.wav -> raw copy
[DEPACK] Audio/phil2_4.wav -> raw copy
[DEPACK] Audio/phil2_5.wav -> raw copy
[DEPACK] Audio/phil2_6.wav -> raw copy
[DEPACK] Audio/phil2_7.wav -> raw copy
[DEPACK] Audio/phil2_8.wav -> raw copy
[DEPACK] Audio/phil2_9.wav -> raw copy
[DEPACK] Audio/phil_1.mp3 -> raw copy
[DEPACK] Audio/phil_2.mp3 -> raw copy
[DEPACK] Audio/piss_01.wav -> raw copy
[DEPACK] Audio/piss_02.wav -> raw copy
[DEPACK] Audio/piss_03.wav -> raw copy
[DEPACK] Audio/piss_04.wav -> raw copy
[DEPACK] Audio/piss_05.wav -> raw copy
[DEPACK] Audio/piss_06.wav -> raw copy
[DEPACK] Audio/piss_07.wav -> raw copy
[DEPACK] Audio/piss_08.wav -> raw copy
[DEPACK] Audio/piss_09.wav -> raw copy
[DEPACK] Audio/piss_10.wav -> raw copy
[DEPACK] Audio/piss_11.wav -> raw copy
[DEPACK] Audio/piss_12.wav -> raw copy
[DEPACK] Audio/piss_13.wav -> raw copy
[DEPACK] Audio/piss_14.wav -> raw copy
[DEPACK] Audio/piss_15.wav -> raw copy
[DEPACK] Audio/piss_16.wav -> raw copy
[DEPACK] Audio/piss_17.wav -> raw copy
[DEPACK] Audio/piss_18.wav -> raw copy
[DEPACK] Audio/piss_19.wav -> raw copy
[DEPACK] Audio/police.mp3 -> raw copy
[DEPACK] Audio/porn1_1.wav -> raw copy
[DEPACK] Audio/porn1_2.wav -> raw copy
[DEPACK] Audio/porn1_3.wav -> raw copy
[DEPACK] Audio/porn1_4.wav -> raw copy
[DEPACK] Audio/porn1_5.wav -> raw copy
[DEPACK] Audio/porn1_6.wav -> raw copy
[DEPACK] Audio/porn1_7.wav -> raw copy
[DEPACK] Audio/porn1_8.wav -> raw copy
[DEPACK] Audio/porn1_9.wav -> raw copy
[DEPACK] Audio/porn3_1.wav -> raw copy
[DEPACK] Audio/porn3_2.wav -> raw copy
[DEPACK] Audio/porn3_3.wav -> raw copy
[DEPACK] Audio/porn3_4.wav -> raw copy
[DEPACK] Audio/porn_1.mp3 -> raw copy
[DEPACK] Audio/porn_2.mp3 -> raw copy
[DEPACK] Audio/porn_3.mp3 -> raw copy
[DEPACK] Audio/porn_4.mp3 -> raw copy
[DEPACK] Audio/prn1_10.wav -> raw copy
[DEPACK] Audio/prn1_11.wav -> raw copy
[DEPACK] Audio/prn1_12.wav -> raw copy
[DEPACK] Audio/prn1_13.wav -> raw copy
[DEPACK] Audio/prn1_14.wav -> raw copy
[DEPACK] Audio/prn1_15.wav -> raw copy
[DEPACK] Audio/prn1_16.wav -> raw copy
[DEPACK] Audio/prn1_17.wav -> raw copy
[DEPACK] Audio/prn1_18.wav -> raw copy
[DEPACK] Audio/prn1_19.wav -> raw copy
[DEPACK] Audio/prn1_20.wav -> raw copy
[DEPACK] Audio/prn1_21.wav -> raw copy
[DEPACK] Audio/prn1_3a.wav -> raw copy
[DEPACK] Audio/psych_1.wav -> raw copy
[DEPACK] Audio/psych_2.wav -> raw copy
[DEPACK] Audio/race1.wav -> raw copy
[DEPACK] Audio/race10.wav -> raw copy
[DEPACK] Audio/race11.wav -> raw copy
[DEPACK] Audio/race12.wav -> raw copy
[DEPACK] Audio/race13.wav -> raw copy
[DEPACK] Audio/race14.wav -> raw copy
[DEPACK] Audio/race15.wav -> raw copy
[DEPACK] Audio/race2.wav -> raw copy
[DEPACK] Audio/race3.wav -> raw copy
[DEPACK] Audio/race4.wav -> raw copy
[DEPACK] Audio/race5.wav -> raw copy
[DEPACK] Audio/race6.wav -> raw copy
[DEPACK] Audio/race7.wav -> raw copy
[DEPACK] Audio/race8.wav -> raw copy
[DEPACK] Audio/race9.wav -> raw copy
[DEPACK] Audio/resc_1.wav -> raw copy
[DEPACK] Audio/resc_10.wav -> raw copy
[DEPACK] Audio/resc_1a.mp3 -> raw copy
[DEPACK] Audio/resc_2.wav -> raw copy
[DEPACK] Audio/resc_3.wav -> raw copy
[DEPACK] Audio/resc_4.wav -> raw copy
[DEPACK] Audio/resc_5.wav -> raw copy
[DEPACK] Audio/resc_6.wav -> raw copy
[DEPACK] Audio/resc_7.wav -> raw copy
[DEPACK] Audio/resc_8.wav -> raw copy
[DEPACK] Audio/resc_9.wav -> raw copy
[DEPACK] Audio/rok1_1a.wav -> raw copy
[DEPACK] Audio/rok1_1b.wav -> raw copy
[DEPACK] Audio/rok1_5.wav -> raw copy
[DEPACK] Audio/rok1_6.wav -> raw copy
[DEPACK] Audio/rok1_7.wav -> raw copy
[DEPACK] Audio/rok1_8.wav -> raw copy
[DEPACK] Audio/rok1_9.wav -> raw copy
[DEPACK] Audio/rok2_01.wav -> raw copy
[DEPACK] Audio/rok3_1.wav -> raw copy
[DEPACK] Audio/rok3_10.wav -> raw copy
[DEPACK] Audio/rok3_11.wav -> raw copy
[DEPACK] Audio/rok3_12.wav -> raw copy
[DEPACK] Audio/rok3_13.wav -> raw copy
[DEPACK] Audio/rok3_14.wav -> raw copy
[DEPACK] Audio/rok3_15.wav -> raw copy
[DEPACK] Audio/rok3_16.wav -> raw copy
[DEPACK] Audio/rok3_17.wav -> raw copy
[DEPACK] Audio/rok3_18.wav -> raw copy
[DEPACK] Audio/rok3_19.wav -> raw copy
[DEPACK] Audio/rok3_2.wav -> raw copy
[DEPACK] Audio/rok3_20.wav -> raw copy
[DEPACK] Audio/rok3_21.wav -> raw copy
[DEPACK] Audio/rok3_22.wav -> raw copy
[DEPACK] Audio/rok3_23.wav -> raw copy
[DEPACK] Audio/rok3_24.wav -> raw copy
[DEPACK] Audio/rok3_25.wav -> raw copy
[DEPACK] Audio/rok3_26.wav -> raw copy
[DEPACK] Audio/rok3_27.wav -> raw copy
[DEPACK] Audio/rok3_3.wav -> raw copy
[DEPACK] Audio/rok3_4.wav -> raw copy
[DEPACK] Audio/rok3_5.wav -> raw copy
[DEPACK] Audio/rok3_6.wav -> raw copy
[DEPACK] Audio/rok3_62.wav -> raw copy
[DEPACK] Audio/rok3_63.wav -> raw copy
[DEPACK] Audio/rok3_64.wav -> raw copy
[DEPACK] Audio/rok3_65.wav -> raw copy
[DEPACK] Audio/rok3_66.wav -> raw copy
[DEPACK] Audio/rok3_67.wav -> raw copy
[DEPACK] Audio/rok3_68.wav -> raw copy
[DEPACK] Audio/rok3_69.wav -> raw copy
[DEPACK] Audio/rok3_7.wav -> raw copy
[DEPACK] Audio/rok3_70.wav -> raw copy
[DEPACK] Audio/rok3_71.wav -> raw copy
[DEPACK] Audio/rok3_73.wav -> raw copy
[DEPACK] Audio/rok3_8.wav -> raw copy
[DEPACK] Audio/rok3_9.wav -> raw copy
[DEPACK] Audio/rok_1.mp3 -> raw copy
[DEPACK] Audio/rok_2.mp3 -> raw copy
[DEPACK] Audio/rok_3a.mp3 -> raw copy
[DEPACK] Audio/sfx.RAW + Audio/sfx.SDT -> sfx archive (9941 entries)
[SKIP] Audio/sfx.SDT (paired companion)
[DEPACK] Audio/shaft01.wav -> raw copy
[DEPACK] Audio/shaft02.wav -> raw copy
[DEPACK] Audio/shaft03.wav -> raw copy
[DEPACK] Audio/shaft04.wav -> raw copy
[DEPACK] Audio/shaft05.wav -> raw copy
[DEPACK] Audio/shaft06.wav -> raw copy
[DEPACK] Audio/shaft07.wav -> raw copy
[DEPACK] Audio/shaft08.wav -> raw copy
[DEPACK] Audio/shark_1.wav -> raw copy
[DEPACK] Audio/shark_2.wav -> raw copy
[DEPACK] Audio/shark_3.wav -> raw copy
[DEPACK] Audio/shark_4.wav -> raw copy
[DEPACK] Audio/shark_5.wav -> raw copy
[DEPACK] Audio/star_1.wav -> raw copy
[DEPACK] Audio/star_2.wav -> raw copy
[DEPACK] Audio/star_3.wav -> raw copy
[DEPACK] Audio/star_4.wav -> raw copy
[DEPACK] Audio/stripa.mp3 -> raw copy
[DEPACK] Audio/tax1_1.wav -> raw copy
[DEPACK] Audio/tax1_2.wav -> raw copy
[DEPACK] Audio/tax1_3.wav -> raw copy
[DEPACK] Audio/tax1_4.wav -> raw copy
[DEPACK] Audio/tax1_5.wav -> raw copy
[DEPACK] Audio/tax2_1.wav -> raw copy
[DEPACK] Audio/tax2_2.wav -> raw copy
[DEPACK] Audio/tax2_3.wav -> raw copy
[DEPACK] Audio/tax2_4.wav -> raw copy
[DEPACK] Audio/tax2_5.wav -> raw copy
[DEPACK] Audio/tax2_6.wav -> raw copy
[DEPACK] Audio/tax2_7.wav -> raw copy
[DEPACK] Audio/tax3_1.wav -> raw copy
[DEPACK] Audio/tax3_2.wav -> raw copy
[DEPACK] Audio/tax3_3.wav -> raw copy
[DEPACK] Audio/tax3_4.wav -> raw copy
[DEPACK] Audio/tax3_5.wav -> raw copy
[DEPACK] Audio/tax_1.mp3 -> raw copy
[DEPACK] Audio/taxi.mp3 -> raw copy
[DEPACK] Audio/tex1_1.wav -> raw copy
[DEPACK] Audio/tex1_2.wav -> raw copy
[DEPACK] Audio/tex1_3.wav -> raw copy
[DEPACK] Audio/tex1_4.wav -> raw copy
[DEPACK] Audio/tex1_5.wav -> raw copy
[DEPACK] Audio/tex1_6.wav -> raw copy
[DEPACK] Audio/tex2_1.wav -> raw copy
[DEPACK] Audio/tex3_1.wav -> raw copy
[DEPACK] Audio/tex3_2.wav -> raw copy
[DEPACK] Audio/tex3_3.wav -> raw copy
[DEPACK] Audio/tex3_4.wav -> raw copy
[DEPACK] Audio/tex3_5.wav -> raw copy
[DEPACK] Audio/tex3_6.wav -> raw copy
[DEPACK] Audio/tex3_7.wav -> raw copy
[DEPACK] Audio/tex3_8.wav -> raw copy
[DEPACK] Audio/tex_1.mp3 -> raw copy
[DEPACK] Audio/tex_2.mp3 -> raw copy
[DEPACK] Audio/tex_3.mp3 -> raw copy
[DEPACK] movies/GTAtitles.mpg -> raw copy
[DEPACK] movies/Logo.mpg -> raw copy
[DEPACK] models/INTRO.TXD -> raw copy
[DEPACK] models/MISC.TXD -> raw copy
[DEPACK] models/fonts.txd -> raw copy
[DEPACK] models/fronten1.txd -> raw copy
[DEPACK] models/fronten2.txd -> raw copy
[DEPACK] models/generic.txd -> raw copy
[SKIP] models/gta3.dir (paired companion)
[DEPACK] models/gta3.img -> IMG archive (6043 entries)
[DEPACK] models/hud.txd -> raw copy
[DEPACK] models/particle.txd -> raw copy
[DEPACK] models/generic/air_vlo.DFF -> raw copy
[DEPACK] models/generic/arrow.DFF -> raw copy
[DEPACK] models/generic/player.bmp -> raw copy
[DEPACK] models/generic/wheels.DFF -> raw copy
[DEPACK] models/generic/wheels.TXD -> raw copy
[DEPACK] models/generic/zonecylb.DFF -> raw copy
[DEPACK] models/coll/generic.col -> raw copy
[DEPACK] models/coll/peds.col -> raw copy
[DEPACK] models/coll/vehicles.col -> raw copy
[DEPACK] models/coll/weapons.col -> raw copy
[SKIP] anim/cuts.dir (paired companion)
[DEPACK] anim/cuts.img -> IMG archive (148 entries)
[DEPACK] anim/ped.ifp -> raw copy

[DEPACK] Complete. Manifest: /home/hp/vicecity/gta-vice-city_202110/iso/ext/manifest.json
[DEPACK] Items: 1425, Errors: 0
```

</details>

## Repacking logs : 
<details>
<summary>Click to expand repacking logs:</summary>

```
[REPACK] Mss32.dll -> raw copy
[REPACK] compress_assets.py -> raw copy
[REPACK] extract_all.py -> raw copy
[REPACK] gta-vc.exe -> raw copy
[REPACK] gta-vc.exe.bak -> raw copy
[REPACK] repack_assets.sh -> raw copy
[REPACK] mss/Mp3dec.asi -> raw copy
[REPACK] mss/Mssa3d.m3d -> raw copy
[REPACK] mss/Mssa3d2.m3d -> raw copy
[REPACK] mss/Mssds3dh.m3d -> raw copy
[REPACK] mss/Mssds3ds.m3d -> raw copy
[REPACK] mss/Msseax.m3d -> raw copy
[REPACK] mss/Mssfast.m3d -> raw copy
[REPACK] mss/Mssrsx.m3d -> raw copy
[REPACK] mss/Reverb3.flt -> raw copy
[REPACK] mss/msseax3.m3d -> raw copy
[REPACK] data/Cullzone.dat -> raw copy
[REPACK] data/Cullzoneempty.dat -> raw copy
[REPACK] data/WATERPRO.DAT -> raw copy
[REPACK] data/animviewer.dat -> raw copy
[REPACK] data/carcols.dat -> raw copy
[REPACK] data/debug.sc -> raw copy
[REPACK] data/default.dat -> raw copy
[REPACK] data/default.ide -> raw copy
[REPACK] data/fistfite.dat -> raw copy
[REPACK] data/gta_vc.dat -> raw copy
[REPACK] data/handling.cfg -> raw copy
[REPACK] data/info.zon -> raw copy
[REPACK] data/main.sc -> raw copy
[REPACK] data/main.scm -> raw copy
[REPACK] data/map.zon -> raw copy
[REPACK] data/navig.zon -> raw copy
[REPACK] data/object.dat -> raw copy
[REPACK] data/occlu.ipl -> raw copy
[REPACK] data/particle.cfg -> raw copy
[REPACK] data/ped.dat -> raw copy
[REPACK] data/pedgrp.dat -> raw copy
[REPACK] data/pedstats.dat -> raw copy
[REPACK] data/surface.dat -> raw copy
[REPACK] data/timecyc.dat -> raw copy
[REPACK] data/train.dat -> raw copy
[REPACK] data/train2.dat -> raw copy
[REPACK] data/water.dat -> raw copy
[REPACK] data/weapon.dat -> raw copy
[REPACK] data/maps/cull.ipl -> raw copy
[REPACK] data/maps/generic.ide -> raw copy
[REPACK] data/maps/map0.dat -> raw copy
[REPACK] data/maps/map1.dat -> raw copy
[REPACK] data/maps/map2.dat -> raw copy
[REPACK] data/maps/map3.dat -> raw copy
[REPACK] data/maps/map4.dat -> raw copy
[REPACK] data/maps/map5.dat -> raw copy
[REPACK] data/maps/map6.dat -> raw copy
[REPACK] data/maps/map7.dat -> raw copy
[REPACK] data/maps/paths.ipl -> raw copy
[REPACK] data/maps/lawyers/lawyers.col -> raw copy
[REPACK] data/maps/lawyers/lawyers.ide -> raw copy
[REPACK] data/maps/lawyers/lawyers.ipl -> raw copy
[REPACK] data/maps/bridge/bridge.col -> raw copy
[REPACK] data/maps/bridge/bridge.ide -> raw copy
[REPACK] data/maps/bridge/bridge.ipl -> raw copy
[REPACK] data/maps/concerth/concerth.col -> raw copy
[REPACK] data/maps/concerth/concerth.ide -> raw copy
[REPACK] data/maps/concerth/concerth.ipl -> raw copy
[REPACK] data/maps/starisl/starisl.col -> raw copy
[REPACK] data/maps/starisl/starisl.ide -> raw copy
[REPACK] data/maps/starisl/starisl.ipl -> raw copy
[REPACK] data/maps/washintn/washintn.col -> raw copy
[REPACK] data/maps/washintn/washintn.ide -> raw copy
[REPACK] data/maps/washintn/washintn.ipl -> raw copy
[REPACK] data/maps/mall/mall.col -> raw copy
[REPACK] data/maps/mall/mall.ide -> raw copy
[REPACK] data/maps/mall/mall.ipl -> raw copy
[REPACK] data/maps/golf/golf.col -> raw copy
[REPACK] data/maps/golf/golf.ide -> raw copy
[REPACK] data/maps/golf/golf.ipl -> raw copy
[REPACK] data/maps/oceandn/oceandN.col -> raw copy
[REPACK] data/maps/oceandn/oceandN.ide -> raw copy
[REPACK] data/maps/oceandn/oceandN.ipl -> raw copy
[REPACK] data/maps/nbeachbt/nbeachbt.col -> raw copy
[REPACK] data/maps/nbeachbt/nbeachbt.ide -> raw copy
[REPACK] data/maps/nbeachbt/nbeachbt.ipl -> raw copy
[REPACK] data/maps/bar/bar.ide -> raw copy
[REPACK] data/maps/stripclb/stripclb.col -> raw copy
[REPACK] data/maps/stripclb/stripclb.ide -> raw copy
[REPACK] data/maps/stripclb/stripclb.ipl -> raw copy
[REPACK] data/maps/islandsf/islandsf.col -> raw copy
[REPACK] data/maps/islandsf/islandsf.ide -> raw copy
[REPACK] data/maps/islandsf/islandsf.ipl -> raw copy
[REPACK] data/maps/airportN/airportN.col -> raw copy
[REPACK] data/maps/airportN/airportN.ide -> raw copy
[REPACK] data/maps/airportN/airportN.ipl -> raw copy
[REPACK] data/maps/hotel/hotel.col -> raw copy
[REPACK] data/maps/hotel/hotel.ide -> raw copy
[REPACK] data/maps/hotel/hotel.ipl -> raw copy
[REPACK] data/maps/downtown/downtown.col -> raw copy
[REPACK] data/maps/downtown/downtown.ide -> raw copy
[REPACK] data/maps/downtown/downtown.ipl -> raw copy
[REPACK] data/maps/stadint/stadint.col -> raw copy
[REPACK] data/maps/stadint/stadint.ide -> raw copy
[REPACK] data/maps/stadint/stadint.ipl -> raw copy
[REPACK] data/maps/littleha/littleha.col -> raw copy
[REPACK] data/maps/littleha/littleha.ide -> raw copy
[REPACK] data/maps/littleha/littleha.ipl -> raw copy
[REPACK] data/maps/haitiN/haitiN.ide -> raw copy
[REPACK] data/maps/haitiN/haitin.col -> raw copy
[REPACK] data/maps/haitiN/haitin.ipl -> raw copy
[REPACK] data/maps/bank/bank.col -> raw copy
[REPACK] data/maps/bank/bank.ide -> raw copy
[REPACK] data/maps/bank/bank.ipl -> raw copy
[REPACK] data/maps/downtows/downtows.col -> raw copy
[REPACK] data/maps/downtows/downtows.ide -> raw copy
[REPACK] data/maps/downtows/downtows.ipl -> raw copy
[REPACK] data/maps/nbeachw/nbeachw.col -> raw copy
[REPACK] data/maps/nbeachw/nbeachw.ide -> raw copy
[REPACK] data/maps/nbeachw/nbeachw.ipl -> raw copy
[REPACK] data/maps/cisland/cisland.col -> raw copy
[REPACK] data/maps/cisland/cisland.ide -> raw copy
[REPACK] data/maps/cisland/cisland.ipl -> raw copy
[REPACK] data/maps/club/CLUB.col -> raw copy
[REPACK] data/maps/club/CLUB.ipl -> raw copy
[REPACK] data/maps/club/club.ide -> raw copy
[REPACK] data/maps/mansion/mansion.col -> raw copy
[REPACK] data/maps/mansion/mansion.ide -> raw copy
[REPACK] data/maps/mansion/mansion.ipl -> raw copy
[REPACK] data/maps/haiti/haiti.col -> raw copy
[REPACK] data/maps/haiti/haiti.ide -> raw copy
[REPACK] data/maps/haiti/haiti.ipl -> raw copy
[REPACK] data/maps/yacht/yacht.col -> raw copy
[REPACK] data/maps/yacht/yacht.ide -> raw copy
[REPACK] data/maps/yacht/yacht.ipl -> raw copy
[REPACK] data/maps/nbeach/nbeach.col -> raw copy
[REPACK] data/maps/nbeach/nbeach.ide -> raw copy
[REPACK] data/maps/nbeach/nbeach.ipl -> raw copy
[REPACK] data/maps/airport/airport.col -> raw copy
[REPACK] data/maps/airport/airport.ide -> raw copy
[REPACK] data/maps/airport/airport.ipl -> raw copy
[REPACK] data/maps/washints/washints.col -> raw copy
[REPACK] data/maps/washints/washints.ide -> raw copy
[REPACK] data/maps/washints/washints.ipl -> raw copy
[REPACK] data/maps/oceandrv/oceandrv.col -> raw copy
[REPACK] data/maps/oceandrv/oceandrv.ide -> raw copy
[REPACK] data/maps/oceandrv/oceandrv.ipl -> raw copy
[REPACK] data/maps/docks/docks.col -> raw copy
[REPACK] data/maps/docks/docks.ide -> raw copy
[REPACK] data/maps/docks/docks.ipl -> raw copy
[REPACK] data/paths/flight.dat -> raw copy
[REPACK] data/paths/flight2.dat -> raw copy
[REPACK] data/paths/flight3.dat -> raw copy
[REPACK] data/paths/spath0.dat -> raw copy
[REPACK] TEXT/american.gxt -> raw copy
[REPACK] TEXT/french.gxt -> raw copy
[REPACK] TEXT/german.gxt -> raw copy
[REPACK] TEXT/italian.gxt -> raw copy
[REPACK] TEXT/spanish.gxt -> raw copy
[REPACK] Icons/app.ico -> raw copy
[REPACK] Icons/bin.ico -> raw copy
[REPACK] skins/texture_guide.jpg -> raw copy
[REPACK] mp3/MP3Report.txt -> raw copy
[REPACK] txd/INTRO3.TXD -> raw copy
[REPACK] txd/LOADSC0.TXD -> raw copy
[REPACK] txd/LOADSC1.TXD -> raw copy
[REPACK] txd/LOADSC10.TXD -> raw copy
[REPACK] txd/LOADSC11.TXD -> raw copy
[REPACK] txd/LOADSC12.TXD -> raw copy
[REPACK] txd/LOADSC13.TXD -> raw copy
[REPACK] txd/LOADSC2.TXD -> raw copy
[REPACK] txd/LOADSC3.TXD -> raw copy
[REPACK] txd/LOADSC4.TXD -> raw copy
[REPACK] txd/LOADSC5.TXD -> raw copy
[REPACK] txd/LOADSC6.TXD -> raw copy
[REPACK] txd/LOADSC7.TXD -> raw copy
[REPACK] txd/LOADSC8.TXD -> raw copy
[REPACK] txd/LOADSC9.TXD -> raw copy
[REPACK] txd/NEWS.TXD -> raw copy
[REPACK] txd/SPLASH1.TXD -> raw copy
[REPACK] txd/SPLASH2.TXD -> raw copy
[REPACK] txd/SPLASH3.TXD -> raw copy
[REPACK] txd/intro1.txd -> raw copy
[REPACK] txd/intro2.txd -> raw copy
[REPACK] txd/intro4.txd -> raw copy
[REPACK] txd/outro.txd -> raw copy
[REPACK] Audio/AirHornL.wav -> raw copy
[REPACK] Audio/AirHornR.wav -> raw copy
[REPACK] Audio/BAR_1.wav -> raw copy
[REPACK] Audio/BAR_2.wav -> raw copy
[REPACK] Audio/BAR_3.wav -> raw copy
[REPACK] Audio/BAR_4.wav -> raw copy
[REPACK] Audio/BAR_5.wav -> raw copy
[REPACK] Audio/BAR_6.wav -> raw copy
[REPACK] Audio/BAR_7.wav -> raw copy
[REPACK] Audio/BAR_8.wav -> raw copy
[REPACK] Audio/BK4_35a.wav -> raw copy
[REPACK] Audio/BK4_35b.wav -> raw copy
[REPACK] Audio/BK4_40a.wav -> raw copy
[REPACK] Audio/BeachAmb.mp3 -> raw copy
[REPACK] Audio/BikeRev.wav -> raw copy
[REPACK] Audio/BlowRoof.wav -> raw copy
[REPACK] Audio/CameraL.wav -> raw copy
[REPACK] Audio/CameraR.wav -> raw copy
[REPACK] Audio/CarRev.wav -> raw copy
[REPACK] Audio/Cheer1.wav -> raw copy
[REPACK] Audio/Cheer2.wav -> raw copy
[REPACK] Audio/Cheer3.wav -> raw copy
[REPACK] Audio/Cheer4.wav -> raw copy
[REPACK] Audio/City.mp3 -> raw copy
[REPACK] Audio/DirtRing.mp3 -> raw copy
[REPACK] Audio/EMOTION.adf -> raw copy
[REPACK] Audio/ESPANT.adf -> raw copy
[REPACK] Audio/FEVER.adf -> raw copy
[REPACK] Audio/FIST.mp3 -> raw copy
[REPACK] Audio/FLASH.adf -> raw copy
[REPACK] Audio/Glight.mp3 -> raw copy
[REPACK] Audio/HCity.mp3 -> raw copy
[REPACK] Audio/Hbeach.mp3 -> raw copy
[REPACK] Audio/Hotel.mp3 -> raw copy
[REPACK] Audio/Hwater.mp3 -> raw copy
[REPACK] Audio/InLift.wav -> raw copy
[REPACK] Audio/KCHAT.adf -> raw copy
[REPACK] Audio/Law4Riot.mp3 -> raw copy
[REPACK] Audio/LiftBel.wav -> raw copy
[REPACK] Audio/LiftCl.wav -> raw copy
[REPACK] Audio/LiftOp.wav -> raw copy
[REPACK] Audio/LiftRun.wav -> raw copy
[REPACK] Audio/Malibu.mp3 -> raw copy
[REPACK] Audio/MallAmb.mp3 -> raw copy
[REPACK] Audio/MobR1.wav -> raw copy
[REPACK] Audio/OOH1.wav -> raw copy
[REPACK] Audio/OOH2.wav -> raw copy
[REPACK] Audio/PHIL211.wav -> raw copy
[REPACK] Audio/SFX_01.wav -> raw copy
[REPACK] Audio/SFX_02.wav -> raw copy
[REPACK] Audio/STRIP_1.wav -> raw copy
[REPACK] Audio/STRIP_2.wav -> raw copy
[REPACK] Audio/STRIP_3.wav -> raw copy
[REPACK] Audio/STRIP_4.wav -> raw copy
[REPACK] Audio/STRIP_5.wav -> raw copy
[REPACK] Audio/STRIP_6.wav -> raw copy
[REPACK] Audio/STRIP_7.wav -> raw copy
[REPACK] Audio/STRIP_8.wav -> raw copy
[REPACK] Audio/STRIP_9.wav -> raw copy
[REPACK] Audio/SnipSCRL.wav -> raw copy
[REPACK] Audio/SnipShort.wav -> raw copy
[REPACK] Audio/Strip.mp3 -> raw copy
[REPACK] Audio/VCPR.adf -> raw copy
[REPACK] Audio/VROCK.adf -> raw copy
[REPACK] Audio/WAVE.adf -> raw copy
[REPACK] Audio/WILD.adf -> raw copy
[REPACK] Audio/Water.mp3 -> raw copy
[REPACK] Audio/ambsil.mp3 -> raw copy
[REPACK] Audio/ass_1.mp3 -> raw copy
[REPACK] Audio/ass_1.wav -> raw copy
[REPACK] Audio/ass_10.wav -> raw copy
[REPACK] Audio/ass_11.wav -> raw copy
[REPACK] Audio/ass_12.wav -> raw copy
[REPACK] Audio/ass_13.wav -> raw copy
[REPACK] Audio/ass_14.wav -> raw copy
[REPACK] Audio/ass_2.mp3 -> raw copy
[REPACK] Audio/ass_2.wav -> raw copy
[REPACK] Audio/ass_3.wav -> raw copy
[REPACK] Audio/ass_4.wav -> raw copy
[REPACK] Audio/ass_5.wav -> raw copy
[REPACK] Audio/ass_6.wav -> raw copy
[REPACK] Audio/ass_7.wav -> raw copy
[REPACK] Audio/ass_8.wav -> raw copy
[REPACK] Audio/ass_9.wav -> raw copy
[REPACK] Audio/band_01.wav -> raw copy
[REPACK] Audio/band_02.wav -> raw copy
[REPACK] Audio/band_03.wav -> raw copy
[REPACK] Audio/band_04.wav -> raw copy
[REPACK] Audio/band_05.wav -> raw copy
[REPACK] Audio/band_06.wav -> raw copy
[REPACK] Audio/band_07.wav -> raw copy
[REPACK] Audio/band_08.wav -> raw copy
[REPACK] Audio/bank_1.mp3 -> raw copy
[REPACK] Audio/bank_2a.mp3 -> raw copy
[REPACK] Audio/bank_2b.mp3 -> raw copy
[REPACK] Audio/bank_3a.mp3 -> raw copy
[REPACK] Audio/bank_3b.mp3 -> raw copy
[REPACK] Audio/bank_4.mp3 -> raw copy
[REPACK] Audio/bclosed.mp3 -> raw copy
[REPACK] Audio/bike1_1.wav -> raw copy
[REPACK] Audio/bike1_2.wav -> raw copy
[REPACK] Audio/bike1_3.wav -> raw copy
[REPACK] Audio/bike_1.mp3 -> raw copy
[REPACK] Audio/bike_2.mp3 -> raw copy
[REPACK] Audio/bike_3.mp3 -> raw copy
[REPACK] Audio/bjm1_20.wav -> raw copy
[REPACK] Audio/bjm1_4.wav -> raw copy
[REPACK] Audio/bjm1_5.wav -> raw copy
[REPACK] Audio/bk4_12a.wav -> raw copy
[REPACK] Audio/bk4_12b.wav -> raw copy
[REPACK] Audio/bk4_12c.wav -> raw copy
[REPACK] Audio/bk4_14a.wav -> raw copy
[REPACK] Audio/bk4_14b.wav -> raw copy
[REPACK] Audio/bk4_19a.wav -> raw copy
[REPACK] Audio/bk4_19b.wav -> raw copy
[REPACK] Audio/bk4_20a.wav -> raw copy
[REPACK] Audio/bk4_20b.wav -> raw copy
[REPACK] Audio/bk4_23a.wav -> raw copy
[REPACK] Audio/bk4_23b.wav -> raw copy
[REPACK] Audio/bk4_23c.wav -> raw copy
[REPACK] Audio/bk4_23d.wav -> raw copy
[REPACK] Audio/bk4_24a.wav -> raw copy
[REPACK] Audio/bk4_24b.wav -> raw copy
[REPACK] Audio/bk4_31a.wav -> raw copy
[REPACK] Audio/bk4_31b.wav -> raw copy
[REPACK] Audio/bk4_34a.wav -> raw copy
[REPACK] Audio/bk4_34b.wav -> raw copy
[REPACK] Audio/bk4_40b.wav -> raw copy
[REPACK] Audio/bnk1_1.wav -> raw copy
[REPACK] Audio/bnk1_10.wav -> raw copy
[REPACK] Audio/bnk1_11.wav -> raw copy
[REPACK] Audio/bnk1_12.wav -> raw copy
[REPACK] Audio/bnk1_13.wav -> raw copy
[REPACK] Audio/bnk1_14.wav -> raw copy
[REPACK] Audio/bnk1_2.wav -> raw copy
[REPACK] Audio/bnk1_3.wav -> raw copy
[REPACK] Audio/bnk1_4.wav -> raw copy
[REPACK] Audio/bnk1_5.wav -> raw copy
[REPACK] Audio/bnk1_6.wav -> raw copy
[REPACK] Audio/bnk1_7.wav -> raw copy
[REPACK] Audio/bnk1_8.wav -> raw copy
[REPACK] Audio/bnk2_1.wav -> raw copy
[REPACK] Audio/bnk2_2.wav -> raw copy
[REPACK] Audio/bnk2_3.wav -> raw copy
[REPACK] Audio/bnk2_4.wav -> raw copy
[REPACK] Audio/bnk2_5.wav -> raw copy
[REPACK] Audio/bnk2_6.wav -> raw copy
[REPACK] Audio/bnk2_7.wav -> raw copy
[REPACK] Audio/bnk2_8.wav -> raw copy
[REPACK] Audio/bnk2_9.wav -> raw copy
[REPACK] Audio/bnk3_1.wav -> raw copy
[REPACK] Audio/bnk3_2.wav -> raw copy
[REPACK] Audio/bnk3_3a.wav -> raw copy
[REPACK] Audio/bnk3_3b.wav -> raw copy
[REPACK] Audio/bnk3_3c.wav -> raw copy
[REPACK] Audio/bnk3_4a.wav -> raw copy
[REPACK] Audio/bnk3_4b.wav -> raw copy
[REPACK] Audio/bnk3_4c.wav -> raw copy
[REPACK] Audio/bnk422a.wav -> raw copy
[REPACK] Audio/bnk422b.wav -> raw copy
[REPACK] Audio/bnk450a.wav -> raw copy
[REPACK] Audio/bnk450b.wav -> raw copy
[REPACK] Audio/bnk4_1.wav -> raw copy
[REPACK] Audio/bnk4_10.wav -> raw copy
[REPACK] Audio/bnk4_11.wav -> raw copy
[REPACK] Audio/bnk4_13.wav -> raw copy
[REPACK] Audio/bnk4_15.wav -> raw copy
[REPACK] Audio/bnk4_16.wav -> raw copy
[REPACK] Audio/bnk4_17.wav -> raw copy
[REPACK] Audio/bnk4_18.wav -> raw copy
[REPACK] Audio/bnk4_2.wav -> raw copy
[REPACK] Audio/bnk4_21.wav -> raw copy
[REPACK] Audio/bnk4_25.wav -> raw copy
[REPACK] Audio/bnk4_26.wav -> raw copy
[REPACK] Audio/bnk4_27.wav -> raw copy
[REPACK] Audio/bnk4_28.wav -> raw copy
[REPACK] Audio/bnk4_29.wav -> raw copy
[REPACK] Audio/bnk4_30.wav -> raw copy
[REPACK] Audio/bnk4_32.wav -> raw copy
[REPACK] Audio/bnk4_36.wav -> raw copy
[REPACK] Audio/bnk4_37.wav -> raw copy
[REPACK] Audio/bnk4_38.wav -> raw copy
[REPACK] Audio/bnk4_39.wav -> raw copy
[REPACK] Audio/bnk4_3a.wav -> raw copy
[REPACK] Audio/bnk4_3b.wav -> raw copy
[REPACK] Audio/bnk4_3c.wav -> raw copy
[REPACK] Audio/bnk4_3d.wav -> raw copy
[REPACK] Audio/bnk4_3e.wav -> raw copy
[REPACK] Audio/bnk4_3f.wav -> raw copy
[REPACK] Audio/bnk4_3g.wav -> raw copy
[REPACK] Audio/bnk4_3h.wav -> raw copy
[REPACK] Audio/bnk4_3i.wav -> raw copy
[REPACK] Audio/bnk4_3j.wav -> raw copy
[REPACK] Audio/bnk4_3k.wav -> raw copy
[REPACK] Audio/bnk4_3m.wav -> raw copy
[REPACK] Audio/bnk4_3o.wav -> raw copy
[REPACK] Audio/bnk4_3p.wav -> raw copy
[REPACK] Audio/bnk4_3q.wav -> raw copy
[REPACK] Audio/bnk4_3r.wav -> raw copy
[REPACK] Audio/bnk4_3s.wav -> raw copy
[REPACK] Audio/bnk4_3t.wav -> raw copy
[REPACK] Audio/bnk4_3u.wav -> raw copy
[REPACK] Audio/bnk4_3v.wav -> raw copy
[REPACK] Audio/bnk4_41.wav -> raw copy
[REPACK] Audio/bnk4_42.wav -> raw copy
[REPACK] Audio/bnk4_43.wav -> raw copy
[REPACK] Audio/bnk4_44.wav -> raw copy
[REPACK] Audio/bnk4_45.wav -> raw copy
[REPACK] Audio/bnk4_46.wav -> raw copy
[REPACK] Audio/bnk4_47.wav -> raw copy
[REPACK] Audio/bnk4_48.wav -> raw copy
[REPACK] Audio/bnk4_49.wav -> raw copy
[REPACK] Audio/bnk4_4a.wav -> raw copy
[REPACK] Audio/bnk4_4b.wav -> raw copy
[REPACK] Audio/bnk4_5.wav -> raw copy
[REPACK] Audio/bnk4_51.wav -> raw copy
[REPACK] Audio/bnk4_6.wav -> raw copy
[REPACK] Audio/bnk4_7.wav -> raw copy
[REPACK] Audio/bnk4_8.wav -> raw copy
[REPACK] Audio/bnk4_9.wav -> raw copy
[REPACK] Audio/bnk4_94.wav -> raw copy
[REPACK] Audio/bnk4_95.wav -> raw copy
[REPACK] Audio/bnk4_96.wav -> raw copy
[REPACK] Audio/bnk4_97.wav -> raw copy
[REPACK] Audio/bnk4_98.wav -> raw copy
[REPACK] Audio/bnk4_99.wav -> raw copy
[REPACK] Audio/bopen.mp3 -> raw copy
[REPACK] Audio/bud1_1.wav -> raw copy
[REPACK] Audio/bud1_10.wav -> raw copy
[REPACK] Audio/bud1_2.wav -> raw copy
[REPACK] Audio/bud1_3.wav -> raw copy
[REPACK] Audio/bud1_4.wav -> raw copy
[REPACK] Audio/bud1_5.wav -> raw copy
[REPACK] Audio/bud1_9.wav -> raw copy
[REPACK] Audio/bud2_1.wav -> raw copy
[REPACK] Audio/bud2_2.wav -> raw copy
[REPACK] Audio/bud2_3.wav -> raw copy
[REPACK] Audio/bud2_4.wav -> raw copy
[REPACK] Audio/bud2_5.wav -> raw copy
[REPACK] Audio/bud2_6.wav -> raw copy
[REPACK] Audio/bud2_7.wav -> raw copy
[REPACK] Audio/bud3_1.wav -> raw copy
[REPACK] Audio/bud3_1a.wav -> raw copy
[REPACK] Audio/bud3_1b.wav -> raw copy
[REPACK] Audio/bud3_1c.wav -> raw copy
[REPACK] Audio/bud3_2.wav -> raw copy
[REPACK] Audio/bud3_3.wav -> raw copy
[REPACK] Audio/bud3_4.wav -> raw copy
[REPACK] Audio/bud3_5.wav -> raw copy
[REPACK] Audio/bud3_6.wav -> raw copy
[REPACK] Audio/bud3_7.wav -> raw copy
[REPACK] Audio/bud3_8a.wav -> raw copy
[REPACK] Audio/bud3_8b.wav -> raw copy
[REPACK] Audio/bud3_8c.wav -> raw copy
[REPACK] Audio/bud3_9a.wav -> raw copy
[REPACK] Audio/bud3_9b.wav -> raw copy
[REPACK] Audio/bud3_9c.wav -> raw copy
[REPACK] Audio/bud_1.mp3 -> raw copy
[REPACK] Audio/bud_2.mp3 -> raw copy
[REPACK] Audio/bud_3.mp3 -> raw copy
[REPACK] Audio/burg_01.wav -> raw copy
[REPACK] Audio/burg_02.wav -> raw copy
[REPACK] Audio/burg_03.wav -> raw copy
[REPACK] Audio/burg_04.wav -> raw copy
[REPACK] Audio/burg_05.wav -> raw copy
[REPACK] Audio/burg_06.wav -> raw copy
[REPACK] Audio/burg_07.wav -> raw copy
[REPACK] Audio/burg_08.wav -> raw copy
[REPACK] Audio/burg_09.wav -> raw copy
[REPACK] Audio/burg_10.wav -> raw copy
[REPACK] Audio/burg_11.wav -> raw copy
[REPACK] Audio/burg_12.wav -> raw copy
[REPACK] Audio/bust_01.wav -> raw copy
[REPACK] Audio/bust_02.wav -> raw copy
[REPACK] Audio/bust_03.wav -> raw copy
[REPACK] Audio/bust_04.wav -> raw copy
[REPACK] Audio/bust_05.wav -> raw copy
[REPACK] Audio/bust_06.wav -> raw copy
[REPACK] Audio/bust_07.wav -> raw copy
[REPACK] Audio/bust_08.wav -> raw copy
[REPACK] Audio/bust_09.wav -> raw copy
[REPACK] Audio/bust_10.wav -> raw copy
[REPACK] Audio/bust_11.wav -> raw copy
[REPACK] Audio/bust_12.wav -> raw copy
[REPACK] Audio/bust_13.wav -> raw copy
[REPACK] Audio/bust_14.wav -> raw copy
[REPACK] Audio/bust_15.wav -> raw copy
[REPACK] Audio/bust_16.wav -> raw copy
[REPACK] Audio/bust_17.wav -> raw copy
[REPACK] Audio/bust_18.wav -> raw copy
[REPACK] Audio/bust_19.wav -> raw copy
[REPACK] Audio/bust_20.wav -> raw copy
[REPACK] Audio/bust_21.wav -> raw copy
[REPACK] Audio/bust_22.wav -> raw copy
[REPACK] Audio/bust_23.wav -> raw copy
[REPACK] Audio/bust_24.wav -> raw copy
[REPACK] Audio/bust_25.wav -> raw copy
[REPACK] Audio/bust_26.wav -> raw copy
[REPACK] Audio/bust_27.wav -> raw copy
[REPACK] Audio/bust_28.wav -> raw copy
[REPACK] Audio/cap1_10.wav -> raw copy
[REPACK] Audio/cap1_11.wav -> raw copy
[REPACK] Audio/cap1_12.wav -> raw copy
[REPACK] Audio/cap1_2.wav -> raw copy
[REPACK] Audio/cap1_3.wav -> raw copy
[REPACK] Audio/cap1_4.wav -> raw copy
[REPACK] Audio/cap1_5.wav -> raw copy
[REPACK] Audio/cap1_6.wav -> raw copy
[REPACK] Audio/cap1_7.wav -> raw copy
[REPACK] Audio/cap1_8.wav -> raw copy
[REPACK] Audio/cap1_9.wav -> raw copy
[REPACK] Audio/cap_1.mp3 -> raw copy
[REPACK] Audio/car_1.mp3 -> raw copy
[REPACK] Audio/cnt1_1.wav -> raw copy
[REPACK] Audio/cnt1_2.wav -> raw copy
[REPACK] Audio/cnt1_3.wav -> raw copy
[REPACK] Audio/cnt1_4.wav -> raw copy
[REPACK] Audio/cnt1_5.wav -> raw copy
[REPACK] Audio/cnt2_1.wav -> raw copy
[REPACK] Audio/cnt2_2.wav -> raw copy
[REPACK] Audio/cnt2_3.wav -> raw copy
[REPACK] Audio/cnt2_4.wav -> raw copy
[REPACK] Audio/cnt_1a.mp3 -> raw copy
[REPACK] Audio/cnt_1b.mp3 -> raw copy
[REPACK] Audio/cnt_2.mp3 -> raw copy
[REPACK] Audio/cok1_1.wav -> raw copy
[REPACK] Audio/cok1_2.wav -> raw copy
[REPACK] Audio/cok1_3.wav -> raw copy
[REPACK] Audio/cok1_4.wav -> raw copy
[REPACK] Audio/cok1_5.wav -> raw copy
[REPACK] Audio/cok1_6.wav -> raw copy
[REPACK] Audio/cok210a.wav -> raw copy
[REPACK] Audio/cok210b.wav -> raw copy
[REPACK] Audio/cok210c.wav -> raw copy
[REPACK] Audio/cok212a.wav -> raw copy
[REPACK] Audio/cok212b.wav -> raw copy
[REPACK] Audio/cok2_1.wav -> raw copy
[REPACK] Audio/cok2_13.wav -> raw copy
[REPACK] Audio/cok2_14.wav -> raw copy
[REPACK] Audio/cok2_15.wav -> raw copy
[REPACK] Audio/cok2_16.wav -> raw copy
[REPACK] Audio/cok2_2.wav -> raw copy
[REPACK] Audio/cok2_20.wav -> raw copy
[REPACK] Audio/cok2_21.wav -> raw copy
[REPACK] Audio/cok2_3.wav -> raw copy
[REPACK] Audio/cok2_4.wav -> raw copy
[REPACK] Audio/cok2_5.wav -> raw copy
[REPACK] Audio/cok2_6.wav -> raw copy
[REPACK] Audio/cok2_7a.wav -> raw copy
[REPACK] Audio/cok2_7b.wav -> raw copy
[REPACK] Audio/cok2_7c.wav -> raw copy
[REPACK] Audio/cok2_8a.wav -> raw copy
[REPACK] Audio/cok2_8b.wav -> raw copy
[REPACK] Audio/cok2_8c.wav -> raw copy
[REPACK] Audio/cok2_8d.wav -> raw copy
[REPACK] Audio/cok2_9.wav -> raw copy
[REPACK] Audio/cok3_1.wav -> raw copy
[REPACK] Audio/cok3_2.wav -> raw copy
[REPACK] Audio/cok3_3.wav -> raw copy
[REPACK] Audio/cok3_4.wav -> raw copy
[REPACK] Audio/cok4_1.wav -> raw copy
[REPACK] Audio/cok4_10.wav -> raw copy
[REPACK] Audio/cok4_11.wav -> raw copy
[REPACK] Audio/cok4_12.wav -> raw copy
[REPACK] Audio/cok4_13.wav -> raw copy
[REPACK] Audio/cok4_14.wav -> raw copy
[REPACK] Audio/cok4_15.wav -> raw copy
[REPACK] Audio/cok4_16.wav -> raw copy
[REPACK] Audio/cok4_17.wav -> raw copy
[REPACK] Audio/cok4_18.wav -> raw copy
[REPACK] Audio/cok4_19.wav -> raw copy
[REPACK] Audio/cok4_2.wav -> raw copy
[REPACK] Audio/cok4_20.wav -> raw copy
[REPACK] Audio/cok4_21.wav -> raw copy
[REPACK] Audio/cok4_22.wav -> raw copy
[REPACK] Audio/cok4_23.wav -> raw copy
[REPACK] Audio/cok4_24.wav -> raw copy
[REPACK] Audio/cok4_25.wav -> raw copy
[REPACK] Audio/cok4_26.wav -> raw copy
[REPACK] Audio/cok4_27.wav -> raw copy
[REPACK] Audio/cok4_3.wav -> raw copy
[REPACK] Audio/cok4_4.wav -> raw copy
[REPACK] Audio/cok4_5.wav -> raw copy
[REPACK] Audio/cok4_6.wav -> raw copy
[REPACK] Audio/cok4_7.wav -> raw copy
[REPACK] Audio/cok4_8.wav -> raw copy
[REPACK] Audio/cok4_9.wav -> raw copy
[REPACK] Audio/cok4_9a.wav -> raw copy
[REPACK] Audio/cok_1.mp3 -> raw copy
[REPACK] Audio/cok_2a.mp3 -> raw copy
[REPACK] Audio/cok_2b.mp3 -> raw copy
[REPACK] Audio/cok_3.mp3 -> raw copy
[REPACK] Audio/cok_4a.mp3 -> raw copy
[REPACK] Audio/cok_4a2.mp3 -> raw copy
[REPACK] Audio/cok_4b.mp3 -> raw copy
[REPACK] Audio/col1_1.wav -> raw copy
[REPACK] Audio/col1_2.wav -> raw copy
[REPACK] Audio/col1_3.wav -> raw copy
[REPACK] Audio/col1_4.wav -> raw copy
[REPACK] Audio/col1_5.wav -> raw copy
[REPACK] Audio/col1_6.wav -> raw copy
[REPACK] Audio/col1_7.wav -> raw copy
[REPACK] Audio/col1_8.wav -> raw copy
[REPACK] Audio/col2_1.wav -> raw copy
[REPACK] Audio/col2_10.wav -> raw copy
[REPACK] Audio/col2_11.wav -> raw copy
[REPACK] Audio/col2_12.wav -> raw copy
[REPACK] Audio/col2_13.wav -> raw copy
[REPACK] Audio/col2_14.wav -> raw copy
[REPACK] Audio/col2_15.wav -> raw copy
[REPACK] Audio/col2_16.wav -> raw copy
[REPACK] Audio/col2_2.wav -> raw copy
[REPACK] Audio/col2_3.wav -> raw copy
[REPACK] Audio/col2_4.wav -> raw copy
[REPACK] Audio/col2_5.wav -> raw copy
[REPACK] Audio/col2_6a.wav -> raw copy
[REPACK] Audio/col2_7.wav -> raw copy
[REPACK] Audio/col2_8.wav -> raw copy
[REPACK] Audio/col2_9.wav -> raw copy
[REPACK] Audio/col3_1.wav -> raw copy
[REPACK] Audio/col3_10.wav -> raw copy
[REPACK] Audio/col3_11.wav -> raw copy
[REPACK] Audio/col3_12.wav -> raw copy
[REPACK] Audio/col3_13.wav -> raw copy
[REPACK] Audio/col3_14.wav -> raw copy
[REPACK] Audio/col3_15.wav -> raw copy
[REPACK] Audio/col3_16.wav -> raw copy
[REPACK] Audio/col3_17.wav -> raw copy
[REPACK] Audio/col3_18.wav -> raw copy
[REPACK] Audio/col3_19.wav -> raw copy
[REPACK] Audio/col3_2.wav -> raw copy
[REPACK] Audio/col3_20.wav -> raw copy
[REPACK] Audio/col3_21.wav -> raw copy
[REPACK] Audio/col3_23.wav -> raw copy
[REPACK] Audio/col3_24.wav -> raw copy
[REPACK] Audio/col3_25.wav -> raw copy
[REPACK] Audio/col3_2a.wav -> raw copy
[REPACK] Audio/col3_2b.wav -> raw copy
[REPACK] Audio/col3_3.wav -> raw copy
[REPACK] Audio/col3_4.wav -> raw copy
[REPACK] Audio/col3_5.wav -> raw copy
[REPACK] Audio/col3_6.wav -> raw copy
[REPACK] Audio/col3_7.wav -> raw copy
[REPACK] Audio/col3_8.wav -> raw copy
[REPACK] Audio/col3_9.wav -> raw copy
[REPACK] Audio/col4_1.wav -> raw copy
[REPACK] Audio/col4_10.wav -> raw copy
[REPACK] Audio/col4_11.wav -> raw copy
[REPACK] Audio/col4_12.wav -> raw copy
[REPACK] Audio/col4_13.wav -> raw copy
[REPACK] Audio/col4_14.wav -> raw copy
[REPACK] Audio/col4_15.wav -> raw copy
[REPACK] Audio/col4_16.wav -> raw copy
[REPACK] Audio/col4_17.wav -> raw copy
[REPACK] Audio/col4_18.wav -> raw copy
[REPACK] Audio/col4_19.wav -> raw copy
[REPACK] Audio/col4_2.wav -> raw copy
[REPACK] Audio/col4_20.wav -> raw copy
[REPACK] Audio/col4_21.wav -> raw copy
[REPACK] Audio/col4_22.wav -> raw copy
[REPACK] Audio/col4_23.wav -> raw copy
[REPACK] Audio/col4_24.wav -> raw copy
[REPACK] Audio/col4_25.wav -> raw copy
[REPACK] Audio/col4_26.wav -> raw copy
[REPACK] Audio/col4_3.wav -> raw copy
[REPACK] Audio/col4_4.wav -> raw copy
[REPACK] Audio/col4_5.wav -> raw copy
[REPACK] Audio/col4_6.wav -> raw copy
[REPACK] Audio/col4_7.wav -> raw copy
[REPACK] Audio/col4_8.wav -> raw copy
[REPACK] Audio/col4_9.wav -> raw copy
[REPACK] Audio/col5_1.wav -> raw copy
[REPACK] Audio/col5_10.wav -> raw copy
[REPACK] Audio/col5_11.wav -> raw copy
[REPACK] Audio/col5_12.wav -> raw copy
[REPACK] Audio/col5_13.wav -> raw copy
[REPACK] Audio/col5_14.wav -> raw copy
[REPACK] Audio/col5_15.wav -> raw copy
[REPACK] Audio/col5_16.wav -> raw copy
[REPACK] Audio/col5_17.wav -> raw copy
[REPACK] Audio/col5_18.wav -> raw copy
[REPACK] Audio/col5_19.wav -> raw copy
[REPACK] Audio/col5_2.wav -> raw copy
[REPACK] Audio/col5_20.wav -> raw copy
[REPACK] Audio/col5_21.wav -> raw copy
[REPACK] Audio/col5_22.wav -> raw copy
[REPACK] Audio/col5_3.wav -> raw copy
[REPACK] Audio/col5_4.wav -> raw copy
[REPACK] Audio/col5_5.wav -> raw copy
[REPACK] Audio/col5_6.wav -> raw copy
[REPACK] Audio/col5_7.wav -> raw copy
[REPACK] Audio/col5_8.wav -> raw copy
[REPACK] Audio/col5_9.wav -> raw copy
[REPACK] Audio/col_1.mp3 -> raw copy
[REPACK] Audio/col_2.mp3 -> raw copy
[REPACK] Audio/col_3a.mp3 -> raw copy
[REPACK] Audio/col_4a.mp3 -> raw copy
[REPACK] Audio/col_5a.mp3 -> raw copy
[REPACK] Audio/col_5b.mp3 -> raw copy
[REPACK] Audio/crust01.wav -> raw copy
[REPACK] Audio/crust02.wav -> raw copy
[REPACK] Audio/crust03.wav -> raw copy
[REPACK] Audio/crust04.wav -> raw copy
[REPACK] Audio/crust05.wav -> raw copy
[REPACK] Audio/crust06.wav -> raw copy
[REPACK] Audio/crust07.wav -> raw copy
[REPACK] Audio/crust08.wav -> raw copy
[REPACK] Audio/crust09.wav -> raw copy
[REPACK] Audio/cub1_1.wav -> raw copy
[REPACK] Audio/cub1_10.wav -> raw copy
[REPACK] Audio/cub1_2.wav -> raw copy
[REPACK] Audio/cub1_3.wav -> raw copy
[REPACK] Audio/cub1_4.wav -> raw copy
[REPACK] Audio/cub1_5.wav -> raw copy
[REPACK] Audio/cub1_6.wav -> raw copy
[REPACK] Audio/cub1_7.wav -> raw copy
[REPACK] Audio/cub1_8.wav -> raw copy
[REPACK] Audio/cub1_9.wav -> raw copy
[REPACK] Audio/cub2_1.wav -> raw copy
[REPACK] Audio/cub2_10.wav -> raw copy
[REPACK] Audio/cub2_11.wav -> raw copy
[REPACK] Audio/cub2_2.wav -> raw copy
[REPACK] Audio/cub2_3a.wav -> raw copy
[REPACK] Audio/cub2_3b.wav -> raw copy
[REPACK] Audio/cub2_3c.wav -> raw copy
[REPACK] Audio/cub2_4a.wav -> raw copy
[REPACK] Audio/cub2_5.wav -> raw copy
[REPACK] Audio/cub2_6.wav -> raw copy
[REPACK] Audio/cub2_7.wav -> raw copy
[REPACK] Audio/cub2_8.wav -> raw copy
[REPACK] Audio/cub2_9.wav -> raw copy
[REPACK] Audio/cub3_1.wav -> raw copy
[REPACK] Audio/cub3_2.wav -> raw copy
[REPACK] Audio/cub3_3.wav -> raw copy
[REPACK] Audio/cub3_4.wav -> raw copy
[REPACK] Audio/cub4_1.wav -> raw copy
[REPACK] Audio/cub4_10.wav -> raw copy
[REPACK] Audio/cub4_11.wav -> raw copy
[REPACK] Audio/cub4_12.wav -> raw copy
[REPACK] Audio/cub4_13.wav -> raw copy
[REPACK] Audio/cub4_14.wav -> raw copy
[REPACK] Audio/cub4_15.wav -> raw copy
[REPACK] Audio/cub4_16.wav -> raw copy
[REPACK] Audio/cub4_2.wav -> raw copy
[REPACK] Audio/cub4_3.wav -> raw copy
[REPACK] Audio/cub4_4.wav -> raw copy
[REPACK] Audio/cub4_5.wav -> raw copy
[REPACK] Audio/cub4_5a.wav -> raw copy
[REPACK] Audio/cub4_6.wav -> raw copy
[REPACK] Audio/cub4_7.wav -> raw copy
[REPACK] Audio/cub4_8.wav -> raw copy
[REPACK] Audio/cub4_9.wav -> raw copy
[REPACK] Audio/cub_1.mp3 -> raw copy
[REPACK] Audio/cub_2.mp3 -> raw copy
[REPACK] Audio/cub_3.mp3 -> raw copy
[REPACK] Audio/cub_4.mp3 -> raw copy
[REPACK] Audio/drug_1.mp3 -> raw copy
[REPACK] Audio/fin.mp3 -> raw copy
[REPACK] Audio/fin2.mp3 -> raw copy
[REPACK] Audio/fin_10.wav -> raw copy
[REPACK] Audio/fin_11a.wav -> raw copy
[REPACK] Audio/fin_11b.wav -> raw copy
[REPACK] Audio/fin_12a.wav -> raw copy
[REPACK] Audio/fin_12b.wav -> raw copy
[REPACK] Audio/fin_12c.wav -> raw copy
[REPACK] Audio/fin_13.wav -> raw copy
[REPACK] Audio/fin_1a.wav -> raw copy
[REPACK] Audio/fin_1b.wav -> raw copy
[REPACK] Audio/fin_1c.wav -> raw copy
[REPACK] Audio/fin_2b.wav -> raw copy
[REPACK] Audio/fin_2c.wav -> raw copy
[REPACK] Audio/fin_3.wav -> raw copy
[REPACK] Audio/fin_4.wav -> raw copy
[REPACK] Audio/fin_5.wav -> raw copy
[REPACK] Audio/fin_6.wav -> raw copy
[REPACK] Audio/finale.mp3 -> raw copy
[REPACK] Audio/finkill.wav -> raw copy
[REPACK] Audio/fud_01.wav -> raw copy
[REPACK] Audio/fud_02.wav -> raw copy
[REPACK] Audio/fud_03.wav -> raw copy
[REPACK] Audio/fud_04.wav -> raw copy
[REPACK] Audio/fud_05.wav -> raw copy
[REPACK] Audio/fud_06.wav -> raw copy
[REPACK] Audio/fud_07.wav -> raw copy
[REPACK] Audio/fud_08.wav -> raw copy
[REPACK] Audio/fud_09.wav -> raw copy
[REPACK] Audio/fud_10.wav -> raw copy
[REPACK] Audio/fud_11.wav -> raw copy
[REPACK] Audio/fud_12.wav -> raw copy
[REPACK] Audio/fud_13.wav -> raw copy
[REPACK] Audio/fud_14.wav -> raw copy
[REPACK] Audio/fud_15.wav -> raw copy
[REPACK] Audio/fud_16.wav -> raw copy
[REPACK] Audio/fud_17.wav -> raw copy
[REPACK] Audio/fud_18.wav -> raw copy
[REPACK] Audio/fud_19.wav -> raw copy
[REPACK] Audio/fud_20.wav -> raw copy
[REPACK] Audio/gimme01.wav -> raw copy
[REPACK] Audio/gimme02.wav -> raw copy
[REPACK] Audio/gimme03.wav -> raw copy
[REPACK] Audio/gimme04.wav -> raw copy
[REPACK] Audio/gimme05.wav -> raw copy
[REPACK] Audio/gimme06.wav -> raw copy
[REPACK] Audio/gimme07.wav -> raw copy
[REPACK] Audio/gimme08.wav -> raw copy
[REPACK] Audio/gimme09.wav -> raw copy
[REPACK] Audio/gimme10.wav -> raw copy
[REPACK] Audio/gimme11.wav -> raw copy
[REPACK] Audio/gimme12.wav -> raw copy
[REPACK] Audio/gimme13.wav -> raw copy
[REPACK] Audio/gimme14.wav -> raw copy
[REPACK] Audio/gimme15.wav -> raw copy
[REPACK] Audio/golf_1.wav -> raw copy
[REPACK] Audio/golf_2.wav -> raw copy
[REPACK] Audio/golf_3.wav -> raw copy
[REPACK] Audio/hat_1.mp3 -> raw copy
[REPACK] Audio/hat_1a.wav -> raw copy
[REPACK] Audio/hat_2.mp3 -> raw copy
[REPACK] Audio/hat_3.mp3 -> raw copy
[REPACK] Audio/hot1.wav -> raw copy
[REPACK] Audio/hot10.wav -> raw copy
[REPACK] Audio/hot11.wav -> raw copy
[REPACK] Audio/hot12.wav -> raw copy
[REPACK] Audio/hot13.wav -> raw copy
[REPACK] Audio/hot14.wav -> raw copy
[REPACK] Audio/hot15.wav -> raw copy
[REPACK] Audio/hot2.wav -> raw copy
[REPACK] Audio/hot3.wav -> raw copy
[REPACK] Audio/hot4.wav -> raw copy
[REPACK] Audio/hot5.wav -> raw copy
[REPACK] Audio/hot6.wav -> raw copy
[REPACK] Audio/hot7.wav -> raw copy
[REPACK] Audio/hot8.wav -> raw copy
[REPACK] Audio/hot9.wav -> raw copy
[REPACK] Audio/ice_1.mp3 -> raw copy
[REPACK] Audio/int_a.mp3 -> raw copy
[REPACK] Audio/int_b.mp3 -> raw copy
[REPACK] Audio/int_d.mp3 -> raw copy
[REPACK] Audio/int_m.mp3 -> raw copy
[REPACK] Audio/intro1.wav -> raw copy
[REPACK] Audio/intro2.wav -> raw copy
[REPACK] Audio/intro3.wav -> raw copy
[REPACK] Audio/intro4.wav -> raw copy
[REPACK] Audio/job1_1b.wav -> raw copy
[REPACK] Audio/job1_1c.wav -> raw copy
[REPACK] Audio/job1_1d.wav -> raw copy
[REPACK] Audio/job2_1b.wav -> raw copy
[REPACK] Audio/job2_2.wav -> raw copy
[REPACK] Audio/job2_3.wav -> raw copy
[REPACK] Audio/job2_4.wav -> raw copy
[REPACK] Audio/job2_5.wav -> raw copy
[REPACK] Audio/job2_6.wav -> raw copy
[REPACK] Audio/job2_7.wav -> raw copy
[REPACK] Audio/job2_8.wav -> raw copy
[REPACK] Audio/job2_9.wav -> raw copy
[REPACK] Audio/job3_1.wav -> raw copy
[REPACK] Audio/job3_2.wav -> raw copy
[REPACK] Audio/job3_3.wav -> raw copy
[REPACK] Audio/job4_1.wav -> raw copy
[REPACK] Audio/job4_2.wav -> raw copy
[REPACK] Audio/job4_3.wav -> raw copy
[REPACK] Audio/job5_1.wav -> raw copy
[REPACK] Audio/job5_2.wav -> raw copy
[REPACK] Audio/job5_3.wav -> raw copy
[REPACK] Audio/lanamu1.wav -> raw copy
[REPACK] Audio/lanamu2.wav -> raw copy
[REPACK] Audio/lanstp1.wav -> raw copy
[REPACK] Audio/lanstp2.wav -> raw copy
[REPACK] Audio/law1_1.wav -> raw copy
[REPACK] Audio/law1_10.wav -> raw copy
[REPACK] Audio/law1_2.wav -> raw copy
[REPACK] Audio/law1_3.wav -> raw copy
[REPACK] Audio/law1_4.wav -> raw copy
[REPACK] Audio/law1_5.wav -> raw copy
[REPACK] Audio/law1_6.wav -> raw copy
[REPACK] Audio/law1_7.wav -> raw copy
[REPACK] Audio/law1_8.wav -> raw copy
[REPACK] Audio/law1_9.wav -> raw copy
[REPACK] Audio/law2_1.wav -> raw copy
[REPACK] Audio/law2_10.wav -> raw copy
[REPACK] Audio/law2_2.wav -> raw copy
[REPACK] Audio/law2_3.wav -> raw copy
[REPACK] Audio/law2_4.wav -> raw copy
[REPACK] Audio/law2_5.wav -> raw copy
[REPACK] Audio/law2_6.wav -> raw copy
[REPACK] Audio/law2_7.wav -> raw copy
[REPACK] Audio/law2_8.wav -> raw copy
[REPACK] Audio/law2_9.wav -> raw copy
[REPACK] Audio/law3_1.wav -> raw copy
[REPACK] Audio/law3_10.wav -> raw copy
[REPACK] Audio/law3_11.wav -> raw copy
[REPACK] Audio/law3_12.wav -> raw copy
[REPACK] Audio/law3_13.wav -> raw copy
[REPACK] Audio/law3_14.wav -> raw copy
[REPACK] Audio/law3_16.wav -> raw copy
[REPACK] Audio/law3_17.wav -> raw copy
[REPACK] Audio/law3_18.wav -> raw copy
[REPACK] Audio/law3_19.wav -> raw copy
[REPACK] Audio/law3_2.wav -> raw copy
[REPACK] Audio/law3_20.wav -> raw copy
[REPACK] Audio/law3_21.wav -> raw copy
[REPACK] Audio/law3_22.wav -> raw copy
[REPACK] Audio/law3_23.wav -> raw copy
[REPACK] Audio/law3_24.wav -> raw copy
[REPACK] Audio/law3_25.wav -> raw copy
[REPACK] Audio/law3_3.wav -> raw copy
[REPACK] Audio/law3_4.wav -> raw copy
[REPACK] Audio/law3_5.wav -> raw copy
[REPACK] Audio/law3_6.wav -> raw copy
[REPACK] Audio/law4_10.wav -> raw copy
[REPACK] Audio/law4_1a.wav -> raw copy
[REPACK] Audio/law4_1b.wav -> raw copy
[REPACK] Audio/law4_1c.wav -> raw copy
[REPACK] Audio/law4_1d.wav -> raw copy
[REPACK] Audio/law4_3.wav -> raw copy
[REPACK] Audio/law4_4.wav -> raw copy
[REPACK] Audio/law4_5.wav -> raw copy
[REPACK] Audio/law4_6.wav -> raw copy
[REPACK] Audio/law4_7.wav -> raw copy
[REPACK] Audio/law4_8.wav -> raw copy
[REPACK] Audio/law4_9.wav -> raw copy
[REPACK] Audio/law_1a.mp3 -> raw copy
[REPACK] Audio/law_1b.mp3 -> raw copy
[REPACK] Audio/law_2a.mp3 -> raw copy
[REPACK] Audio/law_2b.mp3 -> raw copy
[REPACK] Audio/law_2c.mp3 -> raw copy
[REPACK] Audio/law_3.mp3 -> raw copy
[REPACK] Audio/law_4.mp3 -> raw copy
[REPACK] Audio/merc_39.wav -> raw copy
[REPACK] Audio/miscom.mp3 -> raw copy
[REPACK] Audio/mob_01a.wav -> raw copy
[REPACK] Audio/mob_01b.wav -> raw copy
[REPACK] Audio/mob_01c.wav -> raw copy
[REPACK] Audio/mob_02a.wav -> raw copy
[REPACK] Audio/mob_02b.wav -> raw copy
[REPACK] Audio/mob_02c.wav -> raw copy
[REPACK] Audio/mob_03a.wav -> raw copy
[REPACK] Audio/mob_03b.wav -> raw copy
[REPACK] Audio/mob_03c.wav -> raw copy
[REPACK] Audio/mob_03d.wav -> raw copy
[REPACK] Audio/mob_03e.wav -> raw copy
[REPACK] Audio/mob_04a.wav -> raw copy
[REPACK] Audio/mob_04b.wav -> raw copy
[REPACK] Audio/mob_04c.wav -> raw copy
[REPACK] Audio/mob_04d.wav -> raw copy
[REPACK] Audio/mob_05a.wav -> raw copy
[REPACK] Audio/mob_05b.wav -> raw copy
[REPACK] Audio/mob_05c.wav -> raw copy
[REPACK] Audio/mob_05d.wav -> raw copy
[REPACK] Audio/mob_06a.wav -> raw copy
[REPACK] Audio/mob_06b.wav -> raw copy
[REPACK] Audio/mob_06c.wav -> raw copy
[REPACK] Audio/mob_07a.wav -> raw copy
[REPACK] Audio/mob_07b.wav -> raw copy
[REPACK] Audio/mob_08a.wav -> raw copy
[REPACK] Audio/mob_08b.wav -> raw copy
[REPACK] Audio/mob_08c.wav -> raw copy
[REPACK] Audio/mob_08d.wav -> raw copy
[REPACK] Audio/mob_08e.wav -> raw copy
[REPACK] Audio/mob_08f.wav -> raw copy
[REPACK] Audio/mob_08g.wav -> raw copy
[REPACK] Audio/mob_09a.wav -> raw copy
[REPACK] Audio/mob_09b.wav -> raw copy
[REPACK] Audio/mob_09c.wav -> raw copy
[REPACK] Audio/mob_09d.wav -> raw copy
[REPACK] Audio/mob_09e.wav -> raw copy
[REPACK] Audio/mob_09f.wav -> raw copy
[REPACK] Audio/mob_10a.wav -> raw copy
[REPACK] Audio/mob_10b.wav -> raw copy
[REPACK] Audio/mob_10c.wav -> raw copy
[REPACK] Audio/mob_10d.wav -> raw copy
[REPACK] Audio/mob_10e.wav -> raw copy
[REPACK] Audio/mob_11a.wav -> raw copy
[REPACK] Audio/mob_11b.wav -> raw copy
[REPACK] Audio/mob_11c.wav -> raw copy
[REPACK] Audio/mob_11d.wav -> raw copy
[REPACK] Audio/mob_11e.wav -> raw copy
[REPACK] Audio/mob_11f.wav -> raw copy
[REPACK] Audio/mob_14a.wav -> raw copy
[REPACK] Audio/mob_14b.wav -> raw copy
[REPACK] Audio/mob_14c.wav -> raw copy
[REPACK] Audio/mob_14d.wav -> raw copy
[REPACK] Audio/mob_14e.wav -> raw copy
[REPACK] Audio/mob_14f.wav -> raw copy
[REPACK] Audio/mob_14g.wav -> raw copy
[REPACK] Audio/mob_14h.wav -> raw copy
[REPACK] Audio/mob_16a.wav -> raw copy
[REPACK] Audio/mob_16b.wav -> raw copy
[REPACK] Audio/mob_16c.wav -> raw copy
[REPACK] Audio/mob_16d.wav -> raw copy
[REPACK] Audio/mob_16e.wav -> raw copy
[REPACK] Audio/mob_16f.wav -> raw copy
[REPACK] Audio/mob_16g.wav -> raw copy
[REPACK] Audio/mob_17a.wav -> raw copy
[REPACK] Audio/mob_17b.wav -> raw copy
[REPACK] Audio/mob_17c.wav -> raw copy
[REPACK] Audio/mob_17d.wav -> raw copy
[REPACK] Audio/mob_17e.wav -> raw copy
[REPACK] Audio/mob_17g.wav -> raw copy
[REPACK] Audio/mob_17h.wav -> raw copy
[REPACK] Audio/mob_17i.wav -> raw copy
[REPACK] Audio/mob_17j.wav -> raw copy
[REPACK] Audio/mob_17k.wav -> raw copy
[REPACK] Audio/mob_17l.wav -> raw copy
[REPACK] Audio/mob_18a.wav -> raw copy
[REPACK] Audio/mob_18b.wav -> raw copy
[REPACK] Audio/mob_18c.wav -> raw copy
[REPACK] Audio/mob_18d.wav -> raw copy
[REPACK] Audio/mob_18e.wav -> raw copy
[REPACK] Audio/mob_18f.wav -> raw copy
[REPACK] Audio/mob_18g.wav -> raw copy
[REPACK] Audio/mob_20a.wav -> raw copy
[REPACK] Audio/mob_20b.wav -> raw copy
[REPACK] Audio/mob_20c.wav -> raw copy
[REPACK] Audio/mob_20d.wav -> raw copy
[REPACK] Audio/mob_20e.wav -> raw copy
[REPACK] Audio/mob_24a.wav -> raw copy
[REPACK] Audio/mob_24b.wav -> raw copy
[REPACK] Audio/mob_24c.wav -> raw copy
[REPACK] Audio/mob_24d.wav -> raw copy
[REPACK] Audio/mob_24e.wav -> raw copy
[REPACK] Audio/mob_24f.wav -> raw copy
[REPACK] Audio/mob_24g.wav -> raw copy
[REPACK] Audio/mob_24h.wav -> raw copy
[REPACK] Audio/mob_25a.wav -> raw copy
[REPACK] Audio/mob_25b.wav -> raw copy
[REPACK] Audio/mob_25c.wav -> raw copy
[REPACK] Audio/mob_25d.wav -> raw copy
[REPACK] Audio/mob_26a.wav -> raw copy
[REPACK] Audio/mob_26b.wav -> raw copy
[REPACK] Audio/mob_26c.wav -> raw copy
[REPACK] Audio/mob_26d.wav -> raw copy
[REPACK] Audio/mob_26e.wav -> raw copy
[REPACK] Audio/mob_29a.wav -> raw copy
[REPACK] Audio/mob_29b.wav -> raw copy
[REPACK] Audio/mob_29c.wav -> raw copy
[REPACK] Audio/mob_29d.wav -> raw copy
[REPACK] Audio/mob_29e.wav -> raw copy
[REPACK] Audio/mob_29f.wav -> raw copy
[REPACK] Audio/mob_29g.wav -> raw copy
[REPACK] Audio/mob_30a.wav -> raw copy
[REPACK] Audio/mob_30b.wav -> raw copy
[REPACK] Audio/mob_30c.wav -> raw copy
[REPACK] Audio/mob_30d.wav -> raw copy
[REPACK] Audio/mob_30e.wav -> raw copy
[REPACK] Audio/mob_30f.wav -> raw copy
[REPACK] Audio/mob_33a.wav -> raw copy
[REPACK] Audio/mob_33b.wav -> raw copy
[REPACK] Audio/mob_33c.wav -> raw copy
[REPACK] Audio/mob_33d.wav -> raw copy
[REPACK] Audio/mob_34a.wav -> raw copy
[REPACK] Audio/mob_34b.wav -> raw copy
[REPACK] Audio/mob_34c.wav -> raw copy
[REPACK] Audio/mob_34d.wav -> raw copy
[REPACK] Audio/mob_35a.wav -> raw copy
[REPACK] Audio/mob_35b.wav -> raw copy
[REPACK] Audio/mob_35c.wav -> raw copy
[REPACK] Audio/mob_35d.wav -> raw copy
[REPACK] Audio/mob_36a.wav -> raw copy
[REPACK] Audio/mob_36b.wav -> raw copy
[REPACK] Audio/mob_36c.wav -> raw copy
[REPACK] Audio/mob_40a.wav -> raw copy
[REPACK] Audio/mob_40b.wav -> raw copy
[REPACK] Audio/mob_40c.wav -> raw copy
[REPACK] Audio/mob_40d.wav -> raw copy
[REPACK] Audio/mob_40e.wav -> raw copy
[REPACK] Audio/mob_40f.wav -> raw copy
[REPACK] Audio/mob_40g.wav -> raw copy
[REPACK] Audio/mob_40h.wav -> raw copy
[REPACK] Audio/mob_40i.wav -> raw copy
[REPACK] Audio/mob_41a.wav -> raw copy
[REPACK] Audio/mob_41b.wav -> raw copy
[REPACK] Audio/mob_41c.wav -> raw copy
[REPACK] Audio/mob_41d.wav -> raw copy
[REPACK] Audio/mob_41e.wav -> raw copy
[REPACK] Audio/mob_41f.wav -> raw copy
[REPACK] Audio/mob_41g.wav -> raw copy
[REPACK] Audio/mob_41h.wav -> raw copy
[REPACK] Audio/mob_42a.wav -> raw copy
[REPACK] Audio/mob_42b.wav -> raw copy
[REPACK] Audio/mob_42c.wav -> raw copy
[REPACK] Audio/mob_42d.wav -> raw copy
[REPACK] Audio/mob_42e.wav -> raw copy
[REPACK] Audio/mob_43a.wav -> raw copy
[REPACK] Audio/mob_43b.wav -> raw copy
[REPACK] Audio/mob_43c.wav -> raw copy
[REPACK] Audio/mob_43d.wav -> raw copy
[REPACK] Audio/mob_43e.wav -> raw copy
[REPACK] Audio/mob_43f.wav -> raw copy
[REPACK] Audio/mob_43g.wav -> raw copy
[REPACK] Audio/mob_43h.wav -> raw copy
[REPACK] Audio/mob_45a.wav -> raw copy
[REPACK] Audio/mob_45b.wav -> raw copy
[REPACK] Audio/mob_45c.wav -> raw copy
[REPACK] Audio/mob_45d.wav -> raw copy
[REPACK] Audio/mob_45e.wav -> raw copy
[REPACK] Audio/mob_45f.wav -> raw copy
[REPACK] Audio/mob_45g.wav -> raw copy
[REPACK] Audio/mob_45h.wav -> raw copy
[REPACK] Audio/mob_45i.wav -> raw copy
[REPACK] Audio/mob_45j.wav -> raw copy
[REPACK] Audio/mob_45k.wav -> raw copy
[REPACK] Audio/mob_45l.wav -> raw copy
[REPACK] Audio/mob_45m.wav -> raw copy
[REPACK] Audio/mob_45n.wav -> raw copy
[REPACK] Audio/mob_46a.wav -> raw copy
[REPACK] Audio/mob_46b.wav -> raw copy
[REPACK] Audio/mob_46c.wav -> raw copy
[REPACK] Audio/mob_46d.wav -> raw copy
[REPACK] Audio/mob_46e.wav -> raw copy
[REPACK] Audio/mob_46f.wav -> raw copy
[REPACK] Audio/mob_46g.wav -> raw copy
[REPACK] Audio/mob_46h.wav -> raw copy
[REPACK] Audio/mob_47a.wav -> raw copy
[REPACK] Audio/mob_52C.wav -> raw copy
[REPACK] Audio/mob_52a.wav -> raw copy
[REPACK] Audio/mob_52b.wav -> raw copy
[REPACK] Audio/mob_52d.wav -> raw copy
[REPACK] Audio/mob_52e.wav -> raw copy
[REPACK] Audio/mob_52f.wav -> raw copy
[REPACK] Audio/mob_52g.wav -> raw copy
[REPACK] Audio/mob_52h.wav -> raw copy
[REPACK] Audio/mob_54a.wav -> raw copy
[REPACK] Audio/mob_54b.wav -> raw copy
[REPACK] Audio/mob_54c.wav -> raw copy
[REPACK] Audio/mob_54d.wav -> raw copy
[REPACK] Audio/mob_54e.wav -> raw copy
[REPACK] Audio/mob_55a.wav -> raw copy
[REPACK] Audio/mob_55b.wav -> raw copy
[REPACK] Audio/mob_55c.wav -> raw copy
[REPACK] Audio/mob_55d.wav -> raw copy
[REPACK] Audio/mob_55e.wav -> raw copy
[REPACK] Audio/mob_55f.wav -> raw copy
[REPACK] Audio/mob_56a.wav -> raw copy
[REPACK] Audio/mob_56b.wav -> raw copy
[REPACK] Audio/mob_56c.wav -> raw copy
[REPACK] Audio/mob_56d.wav -> raw copy
[REPACK] Audio/mob_56e.wav -> raw copy
[REPACK] Audio/mob_56f.wav -> raw copy
[REPACK] Audio/mob_57a.wav -> raw copy
[REPACK] Audio/mob_57b.wav -> raw copy
[REPACK] Audio/mob_57c.wav -> raw copy
[REPACK] Audio/mob_57d.wav -> raw copy
[REPACK] Audio/mob_57e.wav -> raw copy
[REPACK] Audio/mob_58a.wav -> raw copy
[REPACK] Audio/mob_58b.wav -> raw copy
[REPACK] Audio/mob_58c.wav -> raw copy
[REPACK] Audio/mob_58d.wav -> raw copy
[REPACK] Audio/mob_58e.wav -> raw copy
[REPACK] Audio/mob_58f.wav -> raw copy
[REPACK] Audio/mob_58g.wav -> raw copy
[REPACK] Audio/mob_61a.wav -> raw copy
[REPACK] Audio/mob_61b.wav -> raw copy
[REPACK] Audio/mob_62a.wav -> raw copy
[REPACK] Audio/mob_62b.wav -> raw copy
[REPACK] Audio/mob_62c.wav -> raw copy
[REPACK] Audio/mob_62d.wav -> raw copy
[REPACK] Audio/mob_63a.wav -> raw copy
[REPACK] Audio/mob_63b.wav -> raw copy
[REPACK] Audio/mob_63c.wav -> raw copy
[REPACK] Audio/mob_63d.wav -> raw copy
[REPACK] Audio/mob_63e.wav -> raw copy
[REPACK] Audio/mob_63f.wav -> raw copy
[REPACK] Audio/mob_63g.wav -> raw copy
[REPACK] Audio/mob_63h.wav -> raw copy
[REPACK] Audio/mob_63i.wav -> raw copy
[REPACK] Audio/mob_63j.wav -> raw copy
[REPACK] Audio/mob_66a.wav -> raw copy
[REPACK] Audio/mob_66b.wav -> raw copy
[REPACK] Audio/mob_68a.wav -> raw copy
[REPACK] Audio/mob_68b.wav -> raw copy
[REPACK] Audio/mob_68c.wav -> raw copy
[REPACK] Audio/mob_68d.wav -> raw copy
[REPACK] Audio/mob_70a.wav -> raw copy
[REPACK] Audio/mob_70b.wav -> raw copy
[REPACK] Audio/mob_71a.wav -> raw copy
[REPACK] Audio/mob_71b.wav -> raw copy
[REPACK] Audio/mob_71c.wav -> raw copy
[REPACK] Audio/mob_71d.wav -> raw copy
[REPACK] Audio/mob_71e.wav -> raw copy
[REPACK] Audio/mob_71f.wav -> raw copy
[REPACK] Audio/mob_71g.wav -> raw copy
[REPACK] Audio/mob_71h.wav -> raw copy
[REPACK] Audio/mob_71i.wav -> raw copy
[REPACK] Audio/mob_71j.wav -> raw copy
[REPACK] Audio/mob_71k.wav -> raw copy
[REPACK] Audio/mob_71l.wav -> raw copy
[REPACK] Audio/mob_71m.wav -> raw copy
[REPACK] Audio/mob_71n.wav -> raw copy
[REPACK] Audio/mob_72a.wav -> raw copy
[REPACK] Audio/mob_72b.wav -> raw copy
[REPACK] Audio/mob_72c.wav -> raw copy
[REPACK] Audio/mob_72d.wav -> raw copy
[REPACK] Audio/mob_72e.wav -> raw copy
[REPACK] Audio/mob_72f.wav -> raw copy
[REPACK] Audio/mob_72g.wav -> raw copy
[REPACK] Audio/mob_73a.wav -> raw copy
[REPACK] Audio/mob_73c.wav -> raw copy
[REPACK] Audio/mob_73d.wav -> raw copy
[REPACK] Audio/mob_73f.wav -> raw copy
[REPACK] Audio/mob_73g.wav -> raw copy
[REPACK] Audio/mob_73i.wav -> raw copy
[REPACK] Audio/mob_95a.wav -> raw copy
[REPACK] Audio/mob_96a.wav -> raw copy
[REPACK] Audio/mob_98a.wav -> raw copy
[REPACK] Audio/mob_99a.wav -> raw copy
[REPACK] Audio/mono10.wav -> raw copy
[REPACK] Audio/mono11.wav -> raw copy
[REPACK] Audio/mono12.wav -> raw copy
[REPACK] Audio/mono13.wav -> raw copy
[REPACK] Audio/mono14.wav -> raw copy
[REPACK] Audio/mono15.wav -> raw copy
[REPACK] Audio/mono16.wav -> raw copy
[REPACK] Audio/mono_1.wav -> raw copy
[REPACK] Audio/mono_2.wav -> raw copy
[REPACK] Audio/mono_3.wav -> raw copy
[REPACK] Audio/mono_4.wav -> raw copy
[REPACK] Audio/mono_5.wav -> raw copy
[REPACK] Audio/mono_6.wav -> raw copy
[REPACK] Audio/mono_7.wav -> raw copy
[REPACK] Audio/mono_8.wav -> raw copy
[REPACK] Audio/mono_9.wav -> raw copy
[REPACK] Audio/pager.wav -> raw copy
[REPACK] Audio/phil1_2.wav -> raw copy
[REPACK] Audio/phil1_3.wav -> raw copy
[REPACK] Audio/phil210.wav -> raw copy
[REPACK] Audio/phil2_1.wav -> raw copy
[REPACK] Audio/phil2_2.wav -> raw copy
[REPACK] Audio/phil2_3.wav -> raw copy
[REPACK] Audio/phil2_4.wav -> raw copy
[REPACK] Audio/phil2_5.wav -> raw copy
[REPACK] Audio/phil2_6.wav -> raw copy
[REPACK] Audio/phil2_7.wav -> raw copy
[REPACK] Audio/phil2_8.wav -> raw copy
[REPACK] Audio/phil2_9.wav -> raw copy
[REPACK] Audio/phil_1.mp3 -> raw copy
[REPACK] Audio/phil_2.mp3 -> raw copy
[REPACK] Audio/piss_01.wav -> raw copy
[REPACK] Audio/piss_02.wav -> raw copy
[REPACK] Audio/piss_03.wav -> raw copy
[REPACK] Audio/piss_04.wav -> raw copy
[REPACK] Audio/piss_05.wav -> raw copy
[REPACK] Audio/piss_06.wav -> raw copy
[REPACK] Audio/piss_07.wav -> raw copy
[REPACK] Audio/piss_08.wav -> raw copy
[REPACK] Audio/piss_09.wav -> raw copy
[REPACK] Audio/piss_10.wav -> raw copy
[REPACK] Audio/piss_11.wav -> raw copy
[REPACK] Audio/piss_12.wav -> raw copy
[REPACK] Audio/piss_13.wav -> raw copy
[REPACK] Audio/piss_14.wav -> raw copy
[REPACK] Audio/piss_15.wav -> raw copy
[REPACK] Audio/piss_16.wav -> raw copy
[REPACK] Audio/piss_17.wav -> raw copy
[REPACK] Audio/piss_18.wav -> raw copy
[REPACK] Audio/piss_19.wav -> raw copy
[REPACK] Audio/police.mp3 -> raw copy
[REPACK] Audio/porn1_1.wav -> raw copy
[REPACK] Audio/porn1_2.wav -> raw copy
[REPACK] Audio/porn1_3.wav -> raw copy
[REPACK] Audio/porn1_4.wav -> raw copy
[REPACK] Audio/porn1_5.wav -> raw copy
[REPACK] Audio/porn1_6.wav -> raw copy
[REPACK] Audio/porn1_7.wav -> raw copy
[REPACK] Audio/porn1_8.wav -> raw copy
[REPACK] Audio/porn1_9.wav -> raw copy
[REPACK] Audio/porn3_1.wav -> raw copy
[REPACK] Audio/porn3_2.wav -> raw copy
[REPACK] Audio/porn3_3.wav -> raw copy
[REPACK] Audio/porn3_4.wav -> raw copy
[REPACK] Audio/porn_1.mp3 -> raw copy
[REPACK] Audio/porn_2.mp3 -> raw copy
[REPACK] Audio/porn_3.mp3 -> raw copy
[REPACK] Audio/porn_4.mp3 -> raw copy
[REPACK] Audio/prn1_10.wav -> raw copy
[REPACK] Audio/prn1_11.wav -> raw copy
[REPACK] Audio/prn1_12.wav -> raw copy
[REPACK] Audio/prn1_13.wav -> raw copy
[REPACK] Audio/prn1_14.wav -> raw copy
[REPACK] Audio/prn1_15.wav -> raw copy
[REPACK] Audio/prn1_16.wav -> raw copy
[REPACK] Audio/prn1_17.wav -> raw copy
[REPACK] Audio/prn1_18.wav -> raw copy
[REPACK] Audio/prn1_19.wav -> raw copy
[REPACK] Audio/prn1_20.wav -> raw copy
[REPACK] Audio/prn1_21.wav -> raw copy
[REPACK] Audio/prn1_3a.wav -> raw copy
[REPACK] Audio/psych_1.wav -> raw copy
[REPACK] Audio/psych_2.wav -> raw copy
[REPACK] Audio/race1.wav -> raw copy
[REPACK] Audio/race10.wav -> raw copy
[REPACK] Audio/race11.wav -> raw copy
[REPACK] Audio/race12.wav -> raw copy
[REPACK] Audio/race13.wav -> raw copy
[REPACK] Audio/race14.wav -> raw copy
[REPACK] Audio/race15.wav -> raw copy
[REPACK] Audio/race2.wav -> raw copy
[REPACK] Audio/race3.wav -> raw copy
[REPACK] Audio/race4.wav -> raw copy
[REPACK] Audio/race5.wav -> raw copy
[REPACK] Audio/race6.wav -> raw copy
[REPACK] Audio/race7.wav -> raw copy
[REPACK] Audio/race8.wav -> raw copy
[REPACK] Audio/race9.wav -> raw copy
[REPACK] Audio/resc_1.wav -> raw copy
[REPACK] Audio/resc_10.wav -> raw copy
[REPACK] Audio/resc_1a.mp3 -> raw copy
[REPACK] Audio/resc_2.wav -> raw copy
[REPACK] Audio/resc_3.wav -> raw copy
[REPACK] Audio/resc_4.wav -> raw copy
[REPACK] Audio/resc_5.wav -> raw copy
[REPACK] Audio/resc_6.wav -> raw copy
[REPACK] Audio/resc_7.wav -> raw copy
[REPACK] Audio/resc_8.wav -> raw copy
[REPACK] Audio/resc_9.wav -> raw copy
[REPACK] Audio/rok1_1a.wav -> raw copy
[REPACK] Audio/rok1_1b.wav -> raw copy
[REPACK] Audio/rok1_5.wav -> raw copy
[REPACK] Audio/rok1_6.wav -> raw copy
[REPACK] Audio/rok1_7.wav -> raw copy
[REPACK] Audio/rok1_8.wav -> raw copy
[REPACK] Audio/rok1_9.wav -> raw copy
[REPACK] Audio/rok2_01.wav -> raw copy
[REPACK] Audio/rok3_1.wav -> raw copy
[REPACK] Audio/rok3_10.wav -> raw copy
[REPACK] Audio/rok3_11.wav -> raw copy
[REPACK] Audio/rok3_12.wav -> raw copy
[REPACK] Audio/rok3_13.wav -> raw copy
[REPACK] Audio/rok3_14.wav -> raw copy
[REPACK] Audio/rok3_15.wav -> raw copy
[REPACK] Audio/rok3_16.wav -> raw copy
[REPACK] Audio/rok3_17.wav -> raw copy
[REPACK] Audio/rok3_18.wav -> raw copy
[REPACK] Audio/rok3_19.wav -> raw copy
[REPACK] Audio/rok3_2.wav -> raw copy
[REPACK] Audio/rok3_20.wav -> raw copy
[REPACK] Audio/rok3_21.wav -> raw copy
[REPACK] Audio/rok3_22.wav -> raw copy
[REPACK] Audio/rok3_23.wav -> raw copy
[REPACK] Audio/rok3_24.wav -> raw copy
[REPACK] Audio/rok3_25.wav -> raw copy
[REPACK] Audio/rok3_26.wav -> raw copy
[REPACK] Audio/rok3_27.wav -> raw copy
[REPACK] Audio/rok3_3.wav -> raw copy
[REPACK] Audio/rok3_4.wav -> raw copy
[REPACK] Audio/rok3_5.wav -> raw copy
[REPACK] Audio/rok3_6.wav -> raw copy
[REPACK] Audio/rok3_62.wav -> raw copy
[REPACK] Audio/rok3_63.wav -> raw copy
[REPACK] Audio/rok3_64.wav -> raw copy
[REPACK] Audio/rok3_65.wav -> raw copy
[REPACK] Audio/rok3_66.wav -> raw copy
[REPACK] Audio/rok3_67.wav -> raw copy
[REPACK] Audio/rok3_68.wav -> raw copy
[REPACK] Audio/rok3_69.wav -> raw copy
[REPACK] Audio/rok3_7.wav -> raw copy
[REPACK] Audio/rok3_70.wav -> raw copy
[REPACK] Audio/rok3_71.wav -> raw copy
[REPACK] Audio/rok3_73.wav -> raw copy
[REPACK] Audio/rok3_8.wav -> raw copy
[REPACK] Audio/rok3_9.wav -> raw copy
[REPACK] Audio/rok_1.mp3 -> raw copy
[REPACK] Audio/rok_2.mp3 -> raw copy
[REPACK] Audio/rok_3a.mp3 -> raw copy
[REPACK] Audio/sfx.RAW + Audio/sfx.SDT -> sfx archive
[REPACK] Audio/shaft01.wav -> raw copy
[REPACK] Audio/shaft02.wav -> raw copy
[REPACK] Audio/shaft03.wav -> raw copy
[REPACK] Audio/shaft04.wav -> raw copy
[REPACK] Audio/shaft05.wav -> raw copy
[REPACK] Audio/shaft06.wav -> raw copy
[REPACK] Audio/shaft07.wav -> raw copy
[REPACK] Audio/shaft08.wav -> raw copy
[REPACK] Audio/shark_1.wav -> raw copy
[REPACK] Audio/shark_2.wav -> raw copy
[REPACK] Audio/shark_3.wav -> raw copy
[REPACK] Audio/shark_4.wav -> raw copy
[REPACK] Audio/shark_5.wav -> raw copy
[REPACK] Audio/star_1.wav -> raw copy
[REPACK] Audio/star_2.wav -> raw copy
[REPACK] Audio/star_3.wav -> raw copy
[REPACK] Audio/star_4.wav -> raw copy
[REPACK] Audio/stripa.mp3 -> raw copy
[REPACK] Audio/tax1_1.wav -> raw copy
[REPACK] Audio/tax1_2.wav -> raw copy
[REPACK] Audio/tax1_3.wav -> raw copy
[REPACK] Audio/tax1_4.wav -> raw copy
[REPACK] Audio/tax1_5.wav -> raw copy
[REPACK] Audio/tax2_1.wav -> raw copy
[REPACK] Audio/tax2_2.wav -> raw copy
[REPACK] Audio/tax2_3.wav -> raw copy
[REPACK] Audio/tax2_4.wav -> raw copy
[REPACK] Audio/tax2_5.wav -> raw copy
[REPACK] Audio/tax2_6.wav -> raw copy
[REPACK] Audio/tax2_7.wav -> raw copy
[REPACK] Audio/tax3_1.wav -> raw copy
[REPACK] Audio/tax3_2.wav -> raw copy
[REPACK] Audio/tax3_3.wav -> raw copy
[REPACK] Audio/tax3_4.wav -> raw copy
[REPACK] Audio/tax3_5.wav -> raw copy
[REPACK] Audio/tax_1.mp3 -> raw copy
[REPACK] Audio/taxi.mp3 -> raw copy
[REPACK] Audio/tex1_1.wav -> raw copy
[REPACK] Audio/tex1_2.wav -> raw copy
[REPACK] Audio/tex1_3.wav -> raw copy
[REPACK] Audio/tex1_4.wav -> raw copy
[REPACK] Audio/tex1_5.wav -> raw copy
[REPACK] Audio/tex1_6.wav -> raw copy
[REPACK] Audio/tex2_1.wav -> raw copy
[REPACK] Audio/tex3_1.wav -> raw copy
[REPACK] Audio/tex3_2.wav -> raw copy
[REPACK] Audio/tex3_3.wav -> raw copy
[REPACK] Audio/tex3_4.wav -> raw copy
[REPACK] Audio/tex3_5.wav -> raw copy
[REPACK] Audio/tex3_6.wav -> raw copy
[REPACK] Audio/tex3_7.wav -> raw copy
[REPACK] Audio/tex3_8.wav -> raw copy
[REPACK] Audio/tex_1.mp3 -> raw copy
[REPACK] Audio/tex_2.mp3 -> raw copy
[REPACK] Audio/tex_3.mp3 -> raw copy
[REPACK] movies/GTAtitles.mpg -> raw copy
[REPACK] movies/Logo.mpg -> raw copy
[REPACK] models/INTRO.TXD -> raw copy
[REPACK] models/MISC.TXD -> raw copy
[REPACK] models/fonts.txd -> raw copy
[REPACK] models/fronten1.txd -> raw copy
[REPACK] models/fronten2.txd -> raw copy
[REPACK] models/generic.txd -> raw copy
[REPACK] models/gta3.img -> IMG archive
[REPACK] models/hud.txd -> raw copy
[REPACK] models/particle.txd -> raw copy
[REPACK] models/generic/air_vlo.DFF -> raw copy
[REPACK] models/generic/arrow.DFF -> raw copy
[REPACK] models/generic/player.bmp -> raw copy
[REPACK] models/generic/wheels.DFF -> raw copy
[REPACK] models/generic/wheels.TXD -> raw copy
[REPACK] models/generic/zonecylb.DFF -> raw copy
[REPACK] models/coll/generic.col -> raw copy
[REPACK] models/coll/peds.col -> raw copy
[REPACK] models/coll/vehicles.col -> raw copy
[REPACK] models/coll/weapons.col -> raw copy
[REPACK] anim/cuts.img -> IMG archive
[REPACK] anim/ped.ifp -> raw copy

[REPACK] Complete. Output: /home/hp/vicecity/gta-vice-city_202110/iso/repacked_v2
[REPACK] Items: 1425, Errors: 0
```

</details>

## Binary matching logs : 
<details>
<summary>Click to expand binary matching logs:</summary>

```

[OK] Mss32.dll
[OK] compress_assets.py
[OK] extract_all.py
[OK] gta-vc.exe
[OK] gta-vc.exe.bak
[OK] repack_assets.sh
[OK] mss/Mp3dec.asi
[OK] mss/Mssa3d.m3d
[OK] mss/Mssa3d2.m3d
[OK] mss/Mssds3dh.m3d
[OK] mss/Mssds3ds.m3d
[OK] mss/Msseax.m3d
[OK] mss/Mssfast.m3d
[OK] mss/Mssrsx.m3d
[OK] mss/Reverb3.flt
[OK] mss/msseax3.m3d
[OK] data/Cullzone.dat
[OK] data/Cullzoneempty.dat
[OK] data/WATERPRO.DAT
[OK] data/animviewer.dat
[OK] data/carcols.dat
[OK] data/debug.sc
[OK] data/default.dat
[OK] data/default.ide
[OK] data/fistfite.dat
[OK] data/gta_vc.dat
[OK] data/handling.cfg
[OK] data/info.zon
[OK] data/main.sc
[OK] data/main.scm
[OK] data/map.zon
[OK] data/navig.zon
[OK] data/object.dat
[OK] data/occlu.ipl
[OK] data/particle.cfg
[OK] data/ped.dat
[OK] data/pedgrp.dat
[OK] data/pedstats.dat
[OK] data/surface.dat
[OK] data/timecyc.dat
[OK] data/train.dat
[OK] data/train2.dat
[OK] data/water.dat
[OK] data/weapon.dat
[OK] data/maps/cull.ipl
[OK] data/maps/generic.ide
[OK] data/maps/map0.dat
[OK] data/maps/map1.dat
[OK] data/maps/map2.dat
[OK] data/maps/map3.dat
[OK] data/maps/map4.dat
[OK] data/maps/map5.dat
[OK] data/maps/map6.dat
[OK] data/maps/map7.dat
[OK] data/maps/paths.ipl
[OK] data/maps/lawyers/lawyers.col
[OK] data/maps/lawyers/lawyers.ide
[OK] data/maps/lawyers/lawyers.ipl
[OK] data/maps/bridge/bridge.col
[OK] data/maps/bridge/bridge.ide
[OK] data/maps/bridge/bridge.ipl
[OK] data/maps/concerth/concerth.col
[OK] data/maps/concerth/concerth.ide
[OK] data/maps/concerth/concerth.ipl
[OK] data/maps/starisl/starisl.col
[OK] data/maps/starisl/starisl.ide
[OK] data/maps/starisl/starisl.ipl
[OK] data/maps/washintn/washintn.col
[OK] data/maps/washintn/washintn.ide
[OK] data/maps/washintn/washintn.ipl
[OK] data/maps/mall/mall.col
[OK] data/maps/mall/mall.ide
[OK] data/maps/mall/mall.ipl
[OK] data/maps/golf/golf.col
[OK] data/maps/golf/golf.ide
[OK] data/maps/golf/golf.ipl
[OK] data/maps/oceandn/oceandN.col
[OK] data/maps/oceandn/oceandN.ide
[OK] data/maps/oceandn/oceandN.ipl
[OK] data/maps/nbeachbt/nbeachbt.col
[OK] data/maps/nbeachbt/nbeachbt.ide
[OK] data/maps/nbeachbt/nbeachbt.ipl
[OK] data/maps/bar/bar.ide
[OK] data/maps/stripclb/stripclb.col
[OK] data/maps/stripclb/stripclb.ide
[OK] data/maps/stripclb/stripclb.ipl
[OK] data/maps/islandsf/islandsf.col
[OK] data/maps/islandsf/islandsf.ide
[OK] data/maps/islandsf/islandsf.ipl
[OK] data/maps/airportN/airportN.col
[OK] data/maps/airportN/airportN.ide
[OK] data/maps/airportN/airportN.ipl
[OK] data/maps/hotel/hotel.col
[OK] data/maps/hotel/hotel.ide
[OK] data/maps/hotel/hotel.ipl
[OK] data/maps/downtown/downtown.col
[OK] data/maps/downtown/downtown.ide
[OK] data/maps/downtown/downtown.ipl
[OK] data/maps/stadint/stadint.col
[OK] data/maps/stadint/stadint.ide
[OK] data/maps/stadint/stadint.ipl
[OK] data/maps/littleha/littleha.col
[OK] data/maps/littleha/littleha.ide
[OK] data/maps/littleha/littleha.ipl
[OK] data/maps/haitiN/haitiN.ide
[OK] data/maps/haitiN/haitin.col
[OK] data/maps/haitiN/haitin.ipl
[OK] data/maps/bank/bank.col
[OK] data/maps/bank/bank.ide
[OK] data/maps/bank/bank.ipl
[OK] data/maps/downtows/downtows.col
[OK] data/maps/downtows/downtows.ide
[OK] data/maps/downtows/downtows.ipl
[OK] data/maps/nbeachw/nbeachw.col
[OK] data/maps/nbeachw/nbeachw.ide
[OK] data/maps/nbeachw/nbeachw.ipl
[OK] data/maps/cisland/cisland.col
[OK] data/maps/cisland/cisland.ide
[OK] data/maps/cisland/cisland.ipl
[OK] data/maps/club/CLUB.col
[OK] data/maps/club/CLUB.ipl
[OK] data/maps/club/club.ide
[OK] data/maps/mansion/mansion.col
[OK] data/maps/mansion/mansion.ide
[OK] data/maps/mansion/mansion.ipl
[OK] data/maps/haiti/haiti.col
[OK] data/maps/haiti/haiti.ide
[OK] data/maps/haiti/haiti.ipl
[OK] data/maps/yacht/yacht.col
[OK] data/maps/yacht/yacht.ide
[OK] data/maps/yacht/yacht.ipl
[OK] data/maps/nbeach/nbeach.col
[OK] data/maps/nbeach/nbeach.ide
[OK] data/maps/nbeach/nbeach.ipl
[OK] data/maps/airport/airport.col
[OK] data/maps/airport/airport.ide
[OK] data/maps/airport/airport.ipl
[OK] data/maps/washints/washints.col
[OK] data/maps/washints/washints.ide
[OK] data/maps/washints/washints.ipl
[OK] data/maps/oceandrv/oceandrv.col
[OK] data/maps/oceandrv/oceandrv.ide
[OK] data/maps/oceandrv/oceandrv.ipl
[OK] data/maps/docks/docks.col
[OK] data/maps/docks/docks.ide
[OK] data/maps/docks/docks.ipl
[OK] data/paths/flight.dat
[OK] data/paths/flight2.dat
[OK] data/paths/flight3.dat
[OK] data/paths/spath0.dat
[OK] TEXT/american.gxt
[OK] TEXT/french.gxt
[OK] TEXT/german.gxt
[OK] TEXT/italian.gxt
[OK] TEXT/spanish.gxt
[OK] Icons/app.ico
[OK] Icons/bin.ico
[OK] skins/texture_guide.jpg
[OK] mp3/MP3Report.txt
[OK] txd/INTRO3.TXD
[OK] txd/LOADSC0.TXD
[OK] txd/LOADSC1.TXD
[OK] txd/LOADSC10.TXD
[OK] txd/LOADSC11.TXD
[OK] txd/LOADSC12.TXD
[OK] txd/LOADSC13.TXD
[OK] txd/LOADSC2.TXD
[OK] txd/LOADSC3.TXD
[OK] txd/LOADSC4.TXD
[OK] txd/LOADSC5.TXD
[OK] txd/LOADSC6.TXD
[OK] txd/LOADSC7.TXD
[OK] txd/LOADSC8.TXD
[OK] txd/LOADSC9.TXD
[OK] txd/NEWS.TXD
[OK] txd/SPLASH1.TXD
[OK] txd/SPLASH2.TXD
[OK] txd/SPLASH3.TXD
[OK] txd/intro1.txd
[OK] txd/intro2.txd
[OK] txd/intro4.txd
[OK] txd/outro.txd
[OK] Audio/AirHornL.wav
[OK] Audio/AirHornR.wav
[OK] Audio/BAR_1.wav
[OK] Audio/BAR_2.wav
[OK] Audio/BAR_3.wav
[OK] Audio/BAR_4.wav
[OK] Audio/BAR_5.wav
[OK] Audio/BAR_6.wav
[OK] Audio/BAR_7.wav
[OK] Audio/BAR_8.wav
[OK] Audio/BK4_35a.wav
[OK] Audio/BK4_35b.wav
[OK] Audio/BK4_40a.wav
[OK] Audio/BeachAmb.mp3
[OK] Audio/BikeRev.wav
[OK] Audio/BlowRoof.wav
[OK] Audio/CameraL.wav
[OK] Audio/CameraR.wav
[OK] Audio/CarRev.wav
[OK] Audio/Cheer1.wav
[OK] Audio/Cheer2.wav
[OK] Audio/Cheer3.wav
[OK] Audio/Cheer4.wav
[OK] Audio/City.mp3
[OK] Audio/DirtRing.mp3
[OK] Audio/EMOTION.adf
[OK] Audio/ESPANT.adf
[OK] Audio/FEVER.adf
[OK] Audio/FIST.mp3
[OK] Audio/FLASH.adf
[OK] Audio/Glight.mp3
[OK] Audio/HCity.mp3
[OK] Audio/Hbeach.mp3
[OK] Audio/Hotel.mp3
[OK] Audio/Hwater.mp3
[OK] Audio/InLift.wav
[OK] Audio/KCHAT.adf
[OK] Audio/Law4Riot.mp3
[OK] Audio/LiftBel.wav
[OK] Audio/LiftCl.wav
[OK] Audio/LiftOp.wav
[OK] Audio/LiftRun.wav
[OK] Audio/Malibu.mp3
[OK] Audio/MallAmb.mp3
[OK] Audio/MobR1.wav
[OK] Audio/OOH1.wav
[OK] Audio/OOH2.wav
[OK] Audio/PHIL211.wav
[OK] Audio/SFX_01.wav
[OK] Audio/SFX_02.wav
[OK] Audio/STRIP_1.wav
[OK] Audio/STRIP_2.wav
[OK] Audio/STRIP_3.wav
[OK] Audio/STRIP_4.wav
[OK] Audio/STRIP_5.wav
[OK] Audio/STRIP_6.wav
[OK] Audio/STRIP_7.wav
[OK] Audio/STRIP_8.wav
[OK] Audio/STRIP_9.wav
[OK] Audio/SnipSCRL.wav
[OK] Audio/SnipShort.wav
[OK] Audio/Strip.mp3
[OK] Audio/VCPR.adf
[OK] Audio/VROCK.adf
[OK] Audio/WAVE.adf
[OK] Audio/WILD.adf
[OK] Audio/Water.mp3
[OK] Audio/ambsil.mp3
[OK] Audio/ass_1.mp3
[OK] Audio/ass_1.wav
[OK] Audio/ass_10.wav
[OK] Audio/ass_11.wav
[OK] Audio/ass_12.wav
[OK] Audio/ass_13.wav
[OK] Audio/ass_14.wav
[OK] Audio/ass_2.mp3
[OK] Audio/ass_2.wav
[OK] Audio/ass_3.wav
[OK] Audio/ass_4.wav
[OK] Audio/ass_5.wav
[OK] Audio/ass_6.wav
[OK] Audio/ass_7.wav
[OK] Audio/ass_8.wav
[OK] Audio/ass_9.wav
[OK] Audio/band_01.wav
[OK] Audio/band_02.wav
[OK] Audio/band_03.wav
[OK] Audio/band_04.wav
[OK] Audio/band_05.wav
[OK] Audio/band_06.wav
[OK] Audio/band_07.wav
[OK] Audio/band_08.wav
[OK] Audio/bank_1.mp3
[OK] Audio/bank_2a.mp3
[OK] Audio/bank_2b.mp3
[OK] Audio/bank_3a.mp3
[OK] Audio/bank_3b.mp3
[OK] Audio/bank_4.mp3
[OK] Audio/bclosed.mp3
[OK] Audio/bike1_1.wav
[OK] Audio/bike1_2.wav
[OK] Audio/bike1_3.wav
[OK] Audio/bike_1.mp3
[OK] Audio/bike_2.mp3
[OK] Audio/bike_3.mp3
[OK] Audio/bjm1_20.wav
[OK] Audio/bjm1_4.wav
[OK] Audio/bjm1_5.wav
[OK] Audio/bk4_12a.wav
[OK] Audio/bk4_12b.wav
[OK] Audio/bk4_12c.wav
[OK] Audio/bk4_14a.wav
[OK] Audio/bk4_14b.wav
[OK] Audio/bk4_19a.wav
[OK] Audio/bk4_19b.wav
[OK] Audio/bk4_20a.wav
[OK] Audio/bk4_20b.wav
[OK] Audio/bk4_23a.wav
[OK] Audio/bk4_23b.wav
[OK] Audio/bk4_23c.wav
[OK] Audio/bk4_23d.wav
[OK] Audio/bk4_24a.wav
[OK] Audio/bk4_24b.wav
[OK] Audio/bk4_31a.wav
[OK] Audio/bk4_31b.wav
[OK] Audio/bk4_34a.wav
[OK] Audio/bk4_34b.wav
[OK] Audio/bk4_40b.wav
[OK] Audio/bnk1_1.wav
[OK] Audio/bnk1_10.wav
[OK] Audio/bnk1_11.wav
[OK] Audio/bnk1_12.wav
[OK] Audio/bnk1_13.wav
[OK] Audio/bnk1_14.wav
[OK] Audio/bnk1_2.wav
[OK] Audio/bnk1_3.wav
[OK] Audio/bnk1_4.wav
[OK] Audio/bnk1_5.wav
[OK] Audio/bnk1_6.wav
[OK] Audio/bnk1_7.wav
[OK] Audio/bnk1_8.wav
[OK] Audio/bnk2_1.wav
[OK] Audio/bnk2_2.wav
[OK] Audio/bnk2_3.wav
[OK] Audio/bnk2_4.wav
[OK] Audio/bnk2_5.wav
[OK] Audio/bnk2_6.wav
[OK] Audio/bnk2_7.wav
[OK] Audio/bnk2_8.wav
[OK] Audio/bnk2_9.wav
[OK] Audio/bnk3_1.wav
[OK] Audio/bnk3_2.wav
[OK] Audio/bnk3_3a.wav
[OK] Audio/bnk3_3b.wav
[OK] Audio/bnk3_3c.wav
[OK] Audio/bnk3_4a.wav
[OK] Audio/bnk3_4b.wav
[OK] Audio/bnk3_4c.wav
[OK] Audio/bnk422a.wav
[OK] Audio/bnk422b.wav
[OK] Audio/bnk450a.wav
[OK] Audio/bnk450b.wav
[OK] Audio/bnk4_1.wav
[OK] Audio/bnk4_10.wav
[OK] Audio/bnk4_11.wav
[OK] Audio/bnk4_13.wav
[OK] Audio/bnk4_15.wav
[OK] Audio/bnk4_16.wav
[OK] Audio/bnk4_17.wav
[OK] Audio/bnk4_18.wav
[OK] Audio/bnk4_2.wav
[OK] Audio/bnk4_21.wav
[OK] Audio/bnk4_25.wav
[OK] Audio/bnk4_26.wav
[OK] Audio/bnk4_27.wav
[OK] Audio/bnk4_28.wav
[OK] Audio/bnk4_29.wav
[OK] Audio/bnk4_30.wav
[OK] Audio/bnk4_32.wav
[OK] Audio/bnk4_36.wav
[OK] Audio/bnk4_37.wav
[OK] Audio/bnk4_38.wav
[OK] Audio/bnk4_39.wav
[OK] Audio/bnk4_3a.wav
[OK] Audio/bnk4_3b.wav
[OK] Audio/bnk4_3c.wav
[OK] Audio/bnk4_3d.wav
[OK] Audio/bnk4_3e.wav
[OK] Audio/bnk4_3f.wav
[OK] Audio/bnk4_3g.wav
[OK] Audio/bnk4_3h.wav
[OK] Audio/bnk4_3i.wav
[OK] Audio/bnk4_3j.wav
[OK] Audio/bnk4_3k.wav
[OK] Audio/bnk4_3m.wav
[OK] Audio/bnk4_3o.wav
[OK] Audio/bnk4_3p.wav
[OK] Audio/bnk4_3q.wav
[OK] Audio/bnk4_3r.wav
[OK] Audio/bnk4_3s.wav
[OK] Audio/bnk4_3t.wav
[OK] Audio/bnk4_3u.wav
[OK] Audio/bnk4_3v.wav
[OK] Audio/bnk4_41.wav
[OK] Audio/bnk4_42.wav
[OK] Audio/bnk4_43.wav
[OK] Audio/bnk4_44.wav
[OK] Audio/bnk4_45.wav
[OK] Audio/bnk4_46.wav
[OK] Audio/bnk4_47.wav
[OK] Audio/bnk4_48.wav
[OK] Audio/bnk4_49.wav
[OK] Audio/bnk4_4a.wav
[OK] Audio/bnk4_4b.wav
[OK] Audio/bnk4_5.wav
[OK] Audio/bnk4_51.wav
[OK] Audio/bnk4_6.wav
[OK] Audio/bnk4_7.wav
[OK] Audio/bnk4_8.wav
[OK] Audio/bnk4_9.wav
[OK] Audio/bnk4_94.wav
[OK] Audio/bnk4_95.wav
[OK] Audio/bnk4_96.wav
[OK] Audio/bnk4_97.wav
[OK] Audio/bnk4_98.wav
[OK] Audio/bnk4_99.wav
[OK] Audio/bopen.mp3
[OK] Audio/bud1_1.wav
[OK] Audio/bud1_10.wav
[OK] Audio/bud1_2.wav
[OK] Audio/bud1_3.wav
[OK] Audio/bud1_4.wav
[OK] Audio/bud1_5.wav
[OK] Audio/bud1_9.wav
[OK] Audio/bud2_1.wav
[OK] Audio/bud2_2.wav
[OK] Audio/bud2_3.wav
[OK] Audio/bud2_4.wav
[OK] Audio/bud2_5.wav
[OK] Audio/bud2_6.wav
[OK] Audio/bud2_7.wav
[OK] Audio/bud3_1.wav
[OK] Audio/bud3_1a.wav
[OK] Audio/bud3_1b.wav
[OK] Audio/bud3_1c.wav
[OK] Audio/bud3_2.wav
[OK] Audio/bud3_3.wav
[OK] Audio/bud3_4.wav
[OK] Audio/bud3_5.wav
[OK] Audio/bud3_6.wav
[OK] Audio/bud3_7.wav
[OK] Audio/bud3_8a.wav
[OK] Audio/bud3_8b.wav
[OK] Audio/bud3_8c.wav
[OK] Audio/bud3_9a.wav
[OK] Audio/bud3_9b.wav
[OK] Audio/bud3_9c.wav
[OK] Audio/bud_1.mp3
[OK] Audio/bud_2.mp3
[OK] Audio/bud_3.mp3
[OK] Audio/burg_01.wav
[OK] Audio/burg_02.wav
[OK] Audio/burg_03.wav
[OK] Audio/burg_04.wav
[OK] Audio/burg_05.wav
[OK] Audio/burg_06.wav
[OK] Audio/burg_07.wav
[OK] Audio/burg_08.wav
[OK] Audio/burg_09.wav
[OK] Audio/burg_10.wav
[OK] Audio/burg_11.wav
[OK] Audio/burg_12.wav
[OK] Audio/bust_01.wav
[OK] Audio/bust_02.wav
[OK] Audio/bust_03.wav
[OK] Audio/bust_04.wav
[OK] Audio/bust_05.wav
[OK] Audio/bust_06.wav
[OK] Audio/bust_07.wav
[OK] Audio/bust_08.wav
[OK] Audio/bust_09.wav
[OK] Audio/bust_10.wav
[OK] Audio/bust_11.wav
[OK] Audio/bust_12.wav
[OK] Audio/bust_13.wav
[OK] Audio/bust_14.wav
[OK] Audio/bust_15.wav
[OK] Audio/bust_16.wav
[OK] Audio/bust_17.wav
[OK] Audio/bust_18.wav
[OK] Audio/bust_19.wav
[OK] Audio/bust_20.wav
[OK] Audio/bust_21.wav
[OK] Audio/bust_22.wav
[OK] Audio/bust_23.wav
[OK] Audio/bust_24.wav
[OK] Audio/bust_25.wav
[OK] Audio/bust_26.wav
[OK] Audio/bust_27.wav
[OK] Audio/bust_28.wav
[OK] Audio/cap1_10.wav
[OK] Audio/cap1_11.wav
[OK] Audio/cap1_12.wav
[OK] Audio/cap1_2.wav
[OK] Audio/cap1_3.wav
[OK] Audio/cap1_4.wav
[OK] Audio/cap1_5.wav
[OK] Audio/cap1_6.wav
[OK] Audio/cap1_7.wav
[OK] Audio/cap1_8.wav
[OK] Audio/cap1_9.wav
[OK] Audio/cap_1.mp3
[OK] Audio/car_1.mp3
[OK] Audio/cnt1_1.wav
[OK] Audio/cnt1_2.wav
[OK] Audio/cnt1_3.wav
[OK] Audio/cnt1_4.wav
[OK] Audio/cnt1_5.wav
[OK] Audio/cnt2_1.wav
[OK] Audio/cnt2_2.wav
[OK] Audio/cnt2_3.wav
[OK] Audio/cnt2_4.wav
[OK] Audio/cnt_1a.mp3
[OK] Audio/cnt_1b.mp3
[OK] Audio/cnt_2.mp3
[OK] Audio/cok1_1.wav
[OK] Audio/cok1_2.wav
[OK] Audio/cok1_3.wav
[OK] Audio/cok1_4.wav
[OK] Audio/cok1_5.wav
[OK] Audio/cok1_6.wav
[OK] Audio/cok210a.wav
[OK] Audio/cok210b.wav
[OK] Audio/cok210c.wav
[OK] Audio/cok212a.wav
[OK] Audio/cok212b.wav
[OK] Audio/cok2_1.wav
[OK] Audio/cok2_13.wav
[OK] Audio/cok2_14.wav
[OK] Audio/cok2_15.wav
[OK] Audio/cok2_16.wav
[OK] Audio/cok2_2.wav
[OK] Audio/cok2_20.wav
[OK] Audio/cok2_21.wav
[OK] Audio/cok2_3.wav
[OK] Audio/cok2_4.wav
[OK] Audio/cok2_5.wav
[OK] Audio/cok2_6.wav
[OK] Audio/cok2_7a.wav
[OK] Audio/cok2_7b.wav
[OK] Audio/cok2_7c.wav
[OK] Audio/cok2_8a.wav
[OK] Audio/cok2_8b.wav
[OK] Audio/cok2_8c.wav
[OK] Audio/cok2_8d.wav
[OK] Audio/cok2_9.wav
[OK] Audio/cok3_1.wav
[OK] Audio/cok3_2.wav
[OK] Audio/cok3_3.wav
[OK] Audio/cok3_4.wav
[OK] Audio/cok4_1.wav
[OK] Audio/cok4_10.wav
[OK] Audio/cok4_11.wav
[OK] Audio/cok4_12.wav
[OK] Audio/cok4_13.wav
[OK] Audio/cok4_14.wav
[OK] Audio/cok4_15.wav
[OK] Audio/cok4_16.wav
[OK] Audio/cok4_17.wav
[OK] Audio/cok4_18.wav
[OK] Audio/cok4_19.wav
[OK] Audio/cok4_2.wav
[OK] Audio/cok4_20.wav
[OK] Audio/cok4_21.wav
[OK] Audio/cok4_22.wav
[OK] Audio/cok4_23.wav
[OK] Audio/cok4_24.wav
[OK] Audio/cok4_25.wav
[OK] Audio/cok4_26.wav
[OK] Audio/cok4_27.wav
[OK] Audio/cok4_3.wav
[OK] Audio/cok4_4.wav
[OK] Audio/cok4_5.wav
[OK] Audio/cok4_6.wav
[OK] Audio/cok4_7.wav
[OK] Audio/cok4_8.wav
[OK] Audio/cok4_9.wav
[OK] Audio/cok4_9a.wav
[OK] Audio/cok_1.mp3
[OK] Audio/cok_2a.mp3
[OK] Audio/cok_2b.mp3
[OK] Audio/cok_3.mp3
[OK] Audio/cok_4a.mp3
[OK] Audio/cok_4a2.mp3
[OK] Audio/cok_4b.mp3
[OK] Audio/col1_1.wav
[OK] Audio/col1_2.wav
[OK] Audio/col1_3.wav
[OK] Audio/col1_4.wav
[OK] Audio/col1_5.wav
[OK] Audio/col1_6.wav
[OK] Audio/col1_7.wav
[OK] Audio/col1_8.wav
[OK] Audio/col2_1.wav
[OK] Audio/col2_10.wav
[OK] Audio/col2_11.wav
[OK] Audio/col2_12.wav
[OK] Audio/col2_13.wav
[OK] Audio/col2_14.wav
[OK] Audio/col2_15.wav
[OK] Audio/col2_16.wav
[OK] Audio/col2_2.wav
[OK] Audio/col2_3.wav
[OK] Audio/col2_4.wav
[OK] Audio/col2_5.wav
[OK] Audio/col2_6a.wav
[OK] Audio/col2_7.wav
[OK] Audio/col2_8.wav
[OK] Audio/col2_9.wav
[OK] Audio/col3_1.wav
[OK] Audio/col3_10.wav
[OK] Audio/col3_11.wav
[OK] Audio/col3_12.wav
[OK] Audio/col3_13.wav
[OK] Audio/col3_14.wav
[OK] Audio/col3_15.wav
[OK] Audio/col3_16.wav
[OK] Audio/col3_17.wav
[OK] Audio/col3_18.wav
[OK] Audio/col3_19.wav
[OK] Audio/col3_2.wav
[OK] Audio/col3_20.wav
[OK] Audio/col3_21.wav
[OK] Audio/col3_23.wav
[OK] Audio/col3_24.wav
[OK] Audio/col3_25.wav
[OK] Audio/col3_2a.wav
[OK] Audio/col3_2b.wav
[OK] Audio/col3_3.wav
[OK] Audio/col3_4.wav
[OK] Audio/col3_5.wav
[OK] Audio/col3_6.wav
[OK] Audio/col3_7.wav
[OK] Audio/col3_8.wav
[OK] Audio/col3_9.wav
[OK] Audio/col4_1.wav
[OK] Audio/col4_10.wav
[OK] Audio/col4_11.wav
[OK] Audio/col4_12.wav
[OK] Audio/col4_13.wav
[OK] Audio/col4_14.wav
[OK] Audio/col4_15.wav
[OK] Audio/col4_16.wav
[OK] Audio/col4_17.wav
[OK] Audio/col4_18.wav
[OK] Audio/col4_19.wav
[OK] Audio/col4_2.wav
[OK] Audio/col4_20.wav
[OK] Audio/col4_21.wav
[OK] Audio/col4_22.wav
[OK] Audio/col4_23.wav
[OK] Audio/col4_24.wav
[OK] Audio/col4_25.wav
[OK] Audio/col4_26.wav
[OK] Audio/col4_3.wav
[OK] Audio/col4_4.wav
[OK] Audio/col4_5.wav
[OK] Audio/col4_6.wav
[OK] Audio/col4_7.wav
[OK] Audio/col4_8.wav
[OK] Audio/col4_9.wav
[OK] Audio/col5_1.wav
[OK] Audio/col5_10.wav
[OK] Audio/col5_11.wav
[OK] Audio/col5_12.wav
[OK] Audio/col5_13.wav
[OK] Audio/col5_14.wav
[OK] Audio/col5_15.wav
[OK] Audio/col5_16.wav
[OK] Audio/col5_17.wav
[OK] Audio/col5_18.wav
[OK] Audio/col5_19.wav
[OK] Audio/col5_2.wav
[OK] Audio/col5_20.wav
[OK] Audio/col5_21.wav
[OK] Audio/col5_22.wav
[OK] Audio/col5_3.wav
[OK] Audio/col5_4.wav
[OK] Audio/col5_5.wav
[OK] Audio/col5_6.wav
[OK] Audio/col5_7.wav
[OK] Audio/col5_8.wav
[OK] Audio/col5_9.wav
[OK] Audio/col_1.mp3
[OK] Audio/col_2.mp3
[OK] Audio/col_3a.mp3
[OK] Audio/col_4a.mp3
[OK] Audio/col_5a.mp3
[OK] Audio/col_5b.mp3
[OK] Audio/crust01.wav
[OK] Audio/crust02.wav
[OK] Audio/crust03.wav
[OK] Audio/crust04.wav
[OK] Audio/crust05.wav
[OK] Audio/crust06.wav
[OK] Audio/crust07.wav
[OK] Audio/crust08.wav
[OK] Audio/crust09.wav
[OK] Audio/cub1_1.wav
[OK] Audio/cub1_10.wav
[OK] Audio/cub1_2.wav
[OK] Audio/cub1_3.wav
[OK] Audio/cub1_4.wav
[OK] Audio/cub1_5.wav
[OK] Audio/cub1_6.wav
[OK] Audio/cub1_7.wav
[OK] Audio/cub1_8.wav
[OK] Audio/cub1_9.wav
[OK] Audio/cub2_1.wav
[OK] Audio/cub2_10.wav
[OK] Audio/cub2_11.wav
[OK] Audio/cub2_2.wav
[OK] Audio/cub2_3a.wav
[OK] Audio/cub2_3b.wav
[OK] Audio/cub2_3c.wav
[OK] Audio/cub2_4a.wav
[OK] Audio/cub2_5.wav
[OK] Audio/cub2_6.wav
[OK] Audio/cub2_7.wav
[OK] Audio/cub2_8.wav
[OK] Audio/cub2_9.wav
[OK] Audio/cub3_1.wav
[OK] Audio/cub3_2.wav
[OK] Audio/cub3_3.wav
[OK] Audio/cub3_4.wav
[OK] Audio/cub4_1.wav
[OK] Audio/cub4_10.wav
[OK] Audio/cub4_11.wav
[OK] Audio/cub4_12.wav
[OK] Audio/cub4_13.wav
[OK] Audio/cub4_14.wav
[OK] Audio/cub4_15.wav
[OK] Audio/cub4_16.wav
[OK] Audio/cub4_2.wav
[OK] Audio/cub4_3.wav
[OK] Audio/cub4_4.wav
[OK] Audio/cub4_5.wav
[OK] Audio/cub4_5a.wav
[OK] Audio/cub4_6.wav
[OK] Audio/cub4_7.wav
[OK] Audio/cub4_8.wav
[OK] Audio/cub4_9.wav
[OK] Audio/cub_1.mp3
[OK] Audio/cub_2.mp3
[OK] Audio/cub_3.mp3
[OK] Audio/cub_4.mp3
[OK] Audio/drug_1.mp3
[OK] Audio/fin.mp3
[OK] Audio/fin2.mp3
[OK] Audio/fin_10.wav
[OK] Audio/fin_11a.wav
[OK] Audio/fin_11b.wav
[OK] Audio/fin_12a.wav
[OK] Audio/fin_12b.wav
[OK] Audio/fin_12c.wav
[OK] Audio/fin_13.wav
[OK] Audio/fin_1a.wav
[OK] Audio/fin_1b.wav
[OK] Audio/fin_1c.wav
[OK] Audio/fin_2b.wav
[OK] Audio/fin_2c.wav
[OK] Audio/fin_3.wav
[OK] Audio/fin_4.wav
[OK] Audio/fin_5.wav
[OK] Audio/fin_6.wav
[OK] Audio/finale.mp3
[OK] Audio/finkill.wav
[OK] Audio/fud_01.wav
[OK] Audio/fud_02.wav
[OK] Audio/fud_03.wav
[OK] Audio/fud_04.wav
[OK] Audio/fud_05.wav
[OK] Audio/fud_06.wav
[OK] Audio/fud_07.wav
[OK] Audio/fud_08.wav
[OK] Audio/fud_09.wav
[OK] Audio/fud_10.wav
[OK] Audio/fud_11.wav
[OK] Audio/fud_12.wav
[OK] Audio/fud_13.wav
[OK] Audio/fud_14.wav
[OK] Audio/fud_15.wav
[OK] Audio/fud_16.wav
[OK] Audio/fud_17.wav
[OK] Audio/fud_18.wav
[OK] Audio/fud_19.wav
[OK] Audio/fud_20.wav
[OK] Audio/gimme01.wav
[OK] Audio/gimme02.wav
[OK] Audio/gimme03.wav
[OK] Audio/gimme04.wav
[OK] Audio/gimme05.wav
[OK] Audio/gimme06.wav
[OK] Audio/gimme07.wav
[OK] Audio/gimme08.wav
[OK] Audio/gimme09.wav
[OK] Audio/gimme10.wav
[OK] Audio/gimme11.wav
[OK] Audio/gimme12.wav
[OK] Audio/gimme13.wav
[OK] Audio/gimme14.wav
[OK] Audio/gimme15.wav
[OK] Audio/golf_1.wav
[OK] Audio/golf_2.wav
[OK] Audio/golf_3.wav
[OK] Audio/hat_1.mp3
[OK] Audio/hat_1a.wav
[OK] Audio/hat_2.mp3
[OK] Audio/hat_3.mp3
[OK] Audio/hot1.wav
[OK] Audio/hot10.wav
[OK] Audio/hot11.wav
[OK] Audio/hot12.wav
[OK] Audio/hot13.wav
[OK] Audio/hot14.wav
[OK] Audio/hot15.wav
[OK] Audio/hot2.wav
[OK] Audio/hot3.wav
[OK] Audio/hot4.wav
[OK] Audio/hot5.wav
[OK] Audio/hot6.wav
[OK] Audio/hot7.wav
[OK] Audio/hot8.wav
[OK] Audio/hot9.wav
[OK] Audio/ice_1.mp3
[OK] Audio/int_a.mp3
[OK] Audio/int_b.mp3
[OK] Audio/int_d.mp3
[OK] Audio/int_m.mp3
[OK] Audio/intro1.wav
[OK] Audio/intro2.wav
[OK] Audio/intro3.wav
[OK] Audio/intro4.wav
[OK] Audio/job1_1b.wav
[OK] Audio/job1_1c.wav
[OK] Audio/job1_1d.wav
[OK] Audio/job2_1b.wav
[OK] Audio/job2_2.wav
[OK] Audio/job2_3.wav
[OK] Audio/job2_4.wav
[OK] Audio/job2_5.wav
[OK] Audio/job2_6.wav
[OK] Audio/job2_7.wav
[OK] Audio/job2_8.wav
[OK] Audio/job2_9.wav
[OK] Audio/job3_1.wav
[OK] Audio/job3_2.wav
[OK] Audio/job3_3.wav
[OK] Audio/job4_1.wav
[OK] Audio/job4_2.wav
[OK] Audio/job4_3.wav
[OK] Audio/job5_1.wav
[OK] Audio/job5_2.wav
[OK] Audio/job5_3.wav
[OK] Audio/lanamu1.wav
[OK] Audio/lanamu2.wav
[OK] Audio/lanstp1.wav
[OK] Audio/lanstp2.wav
[OK] Audio/law1_1.wav
[OK] Audio/law1_10.wav
[OK] Audio/law1_2.wav
[OK] Audio/law1_3.wav
[OK] Audio/law1_4.wav
[OK] Audio/law1_5.wav
[OK] Audio/law1_6.wav
[OK] Audio/law1_7.wav
[OK] Audio/law1_8.wav
[OK] Audio/law1_9.wav
[OK] Audio/law2_1.wav
[OK] Audio/law2_10.wav
[OK] Audio/law2_2.wav
[OK] Audio/law2_3.wav
[OK] Audio/law2_4.wav
[OK] Audio/law2_5.wav
[OK] Audio/law2_6.wav
[OK] Audio/law2_7.wav
[OK] Audio/law2_8.wav
[OK] Audio/law2_9.wav
[OK] Audio/law3_1.wav
[OK] Audio/law3_10.wav
[OK] Audio/law3_11.wav
[OK] Audio/law3_12.wav
[OK] Audio/law3_13.wav
[OK] Audio/law3_14.wav
[OK] Audio/law3_16.wav
[OK] Audio/law3_17.wav
[OK] Audio/law3_18.wav
[OK] Audio/law3_19.wav
[OK] Audio/law3_2.wav
[OK] Audio/law3_20.wav
[OK] Audio/law3_21.wav
[OK] Audio/law3_22.wav
[OK] Audio/law3_23.wav
[OK] Audio/law3_24.wav
[OK] Audio/law3_25.wav
[OK] Audio/law3_3.wav
[OK] Audio/law3_4.wav
[OK] Audio/law3_5.wav
[OK] Audio/law3_6.wav
[OK] Audio/law4_10.wav
[OK] Audio/law4_1a.wav
[OK] Audio/law4_1b.wav
[OK] Audio/law4_1c.wav
[OK] Audio/law4_1d.wav
[OK] Audio/law4_3.wav
[OK] Audio/law4_4.wav
[OK] Audio/law4_5.wav
[OK] Audio/law4_6.wav
[OK] Audio/law4_7.wav
[OK] Audio/law4_8.wav
[OK] Audio/law4_9.wav
[OK] Audio/law_1a.mp3
[OK] Audio/law_1b.mp3
[OK] Audio/law_2a.mp3
[OK] Audio/law_2b.mp3
[OK] Audio/law_2c.mp3
[OK] Audio/law_3.mp3
[OK] Audio/law_4.mp3
[OK] Audio/merc_39.wav
[OK] Audio/miscom.mp3
[OK] Audio/mob_01a.wav
[OK] Audio/mob_01b.wav
[OK] Audio/mob_01c.wav
[OK] Audio/mob_02a.wav
[OK] Audio/mob_02b.wav
[OK] Audio/mob_02c.wav
[OK] Audio/mob_03a.wav
[OK] Audio/mob_03b.wav
[OK] Audio/mob_03c.wav
[OK] Audio/mob_03d.wav
[OK] Audio/mob_03e.wav
[OK] Audio/mob_04a.wav
[OK] Audio/mob_04b.wav
[OK] Audio/mob_04c.wav
[OK] Audio/mob_04d.wav
[OK] Audio/mob_05a.wav
[OK] Audio/mob_05b.wav
[OK] Audio/mob_05c.wav
[OK] Audio/mob_05d.wav
[OK] Audio/mob_06a.wav
[OK] Audio/mob_06b.wav
[OK] Audio/mob_06c.wav
[OK] Audio/mob_07a.wav
[OK] Audio/mob_07b.wav
[OK] Audio/mob_08a.wav
[OK] Audio/mob_08b.wav
[OK] Audio/mob_08c.wav
[OK] Audio/mob_08d.wav
[OK] Audio/mob_08e.wav
[OK] Audio/mob_08f.wav
[OK] Audio/mob_08g.wav
[OK] Audio/mob_09a.wav
[OK] Audio/mob_09b.wav
[OK] Audio/mob_09c.wav
[OK] Audio/mob_09d.wav
[OK] Audio/mob_09e.wav
[OK] Audio/mob_09f.wav
[OK] Audio/mob_10a.wav
[OK] Audio/mob_10b.wav
[OK] Audio/mob_10c.wav
[OK] Audio/mob_10d.wav
[OK] Audio/mob_10e.wav
[OK] Audio/mob_11a.wav
[OK] Audio/mob_11b.wav
[OK] Audio/mob_11c.wav
[OK] Audio/mob_11d.wav
[OK] Audio/mob_11e.wav
[OK] Audio/mob_11f.wav
[OK] Audio/mob_14a.wav
[OK] Audio/mob_14b.wav
[OK] Audio/mob_14c.wav
[OK] Audio/mob_14d.wav
[OK] Audio/mob_14e.wav
[OK] Audio/mob_14f.wav
[OK] Audio/mob_14g.wav
[OK] Audio/mob_14h.wav
[OK] Audio/mob_16a.wav
[OK] Audio/mob_16b.wav
[OK] Audio/mob_16c.wav
[OK] Audio/mob_16d.wav
[OK] Audio/mob_16e.wav
[OK] Audio/mob_16f.wav
[OK] Audio/mob_16g.wav
[OK] Audio/mob_17a.wav
[OK] Audio/mob_17b.wav
[OK] Audio/mob_17c.wav
[OK] Audio/mob_17d.wav
[OK] Audio/mob_17e.wav
[OK] Audio/mob_17g.wav
[OK] Audio/mob_17h.wav
[OK] Audio/mob_17i.wav
[OK] Audio/mob_17j.wav
[OK] Audio/mob_17k.wav
[OK] Audio/mob_17l.wav
[OK] Audio/mob_18a.wav
[OK] Audio/mob_18b.wav
[OK] Audio/mob_18c.wav
[OK] Audio/mob_18d.wav
[OK] Audio/mob_18e.wav
[OK] Audio/mob_18f.wav
[OK] Audio/mob_18g.wav
[OK] Audio/mob_20a.wav
[OK] Audio/mob_20b.wav
[OK] Audio/mob_20c.wav
[OK] Audio/mob_20d.wav
[OK] Audio/mob_20e.wav
[OK] Audio/mob_24a.wav
[OK] Audio/mob_24b.wav
[OK] Audio/mob_24c.wav
[OK] Audio/mob_24d.wav
[OK] Audio/mob_24e.wav
[OK] Audio/mob_24f.wav
[OK] Audio/mob_24g.wav
[OK] Audio/mob_24h.wav
[OK] Audio/mob_25a.wav
[OK] Audio/mob_25b.wav
[OK] Audio/mob_25c.wav
[OK] Audio/mob_25d.wav
[OK] Audio/mob_26a.wav
[OK] Audio/mob_26b.wav
[OK] Audio/mob_26c.wav
[OK] Audio/mob_26d.wav
[OK] Audio/mob_26e.wav
[OK] Audio/mob_29a.wav
[OK] Audio/mob_29b.wav
[OK] Audio/mob_29c.wav
[OK] Audio/mob_29d.wav
[OK] Audio/mob_29e.wav
[OK] Audio/mob_29f.wav
[OK] Audio/mob_29g.wav
[OK] Audio/mob_30a.wav
[OK] Audio/mob_30b.wav
[OK] Audio/mob_30c.wav
[OK] Audio/mob_30d.wav
[OK] Audio/mob_30e.wav
[OK] Audio/mob_30f.wav
[OK] Audio/mob_33a.wav
[OK] Audio/mob_33b.wav
[OK] Audio/mob_33c.wav
[OK] Audio/mob_33d.wav
[OK] Audio/mob_34a.wav
[OK] Audio/mob_34b.wav
[OK] Audio/mob_34c.wav
[OK] Audio/mob_34d.wav
[OK] Audio/mob_35a.wav
[OK] Audio/mob_35b.wav
[OK] Audio/mob_35c.wav
[OK] Audio/mob_35d.wav
[OK] Audio/mob_36a.wav
[OK] Audio/mob_36b.wav
[OK] Audio/mob_36c.wav
[OK] Audio/mob_40a.wav
[OK] Audio/mob_40b.wav
[OK] Audio/mob_40c.wav
[OK] Audio/mob_40d.wav
[OK] Audio/mob_40e.wav
[OK] Audio/mob_40f.wav
[OK] Audio/mob_40g.wav
[OK] Audio/mob_40h.wav
[OK] Audio/mob_40i.wav
[OK] Audio/mob_41a.wav
[OK] Audio/mob_41b.wav
[OK] Audio/mob_41c.wav
[OK] Audio/mob_41d.wav
[OK] Audio/mob_41e.wav
[OK] Audio/mob_41f.wav
[OK] Audio/mob_41g.wav
[OK] Audio/mob_41h.wav
[OK] Audio/mob_42a.wav
[OK] Audio/mob_42b.wav
[OK] Audio/mob_42c.wav
[OK] Audio/mob_42d.wav
[OK] Audio/mob_42e.wav
[OK] Audio/mob_43a.wav
[OK] Audio/mob_43b.wav
[OK] Audio/mob_43c.wav
[OK] Audio/mob_43d.wav
[OK] Audio/mob_43e.wav
[OK] Audio/mob_43f.wav
[OK] Audio/mob_43g.wav
[OK] Audio/mob_43h.wav
[OK] Audio/mob_45a.wav
[OK] Audio/mob_45b.wav
[OK] Audio/mob_45c.wav
[OK] Audio/mob_45d.wav
[OK] Audio/mob_45e.wav
[OK] Audio/mob_45f.wav
[OK] Audio/mob_45g.wav
[OK] Audio/mob_45h.wav
[OK] Audio/mob_45i.wav
[OK] Audio/mob_45j.wav
[OK] Audio/mob_45k.wav
[OK] Audio/mob_45l.wav
[OK] Audio/mob_45m.wav
[OK] Audio/mob_45n.wav
[OK] Audio/mob_46a.wav
[OK] Audio/mob_46b.wav
[OK] Audio/mob_46c.wav
[OK] Audio/mob_46d.wav
[OK] Audio/mob_46e.wav
[OK] Audio/mob_46f.wav
[OK] Audio/mob_46g.wav
[OK] Audio/mob_46h.wav
[OK] Audio/mob_47a.wav
[OK] Audio/mob_52C.wav
[OK] Audio/mob_52a.wav
[OK] Audio/mob_52b.wav
[OK] Audio/mob_52d.wav
[OK] Audio/mob_52e.wav
[OK] Audio/mob_52f.wav
[OK] Audio/mob_52g.wav
[OK] Audio/mob_52h.wav
[OK] Audio/mob_54a.wav
[OK] Audio/mob_54b.wav
[OK] Audio/mob_54c.wav
[OK] Audio/mob_54d.wav
[OK] Audio/mob_54e.wav
[OK] Audio/mob_55a.wav
[OK] Audio/mob_55b.wav
[OK] Audio/mob_55c.wav
[OK] Audio/mob_55d.wav
[OK] Audio/mob_55e.wav
[OK] Audio/mob_55f.wav
[OK] Audio/mob_56a.wav
[OK] Audio/mob_56b.wav
[OK] Audio/mob_56c.wav
[OK] Audio/mob_56d.wav
[OK] Audio/mob_56e.wav
[OK] Audio/mob_56f.wav
[OK] Audio/mob_57a.wav
[OK] Audio/mob_57b.wav
[OK] Audio/mob_57c.wav
[OK] Audio/mob_57d.wav
[OK] Audio/mob_57e.wav
[OK] Audio/mob_58a.wav
[OK] Audio/mob_58b.wav
[OK] Audio/mob_58c.wav
[OK] Audio/mob_58d.wav
[OK] Audio/mob_58e.wav
[OK] Audio/mob_58f.wav
[OK] Audio/mob_58g.wav
[OK] Audio/mob_61a.wav
[OK] Audio/mob_61b.wav
[OK] Audio/mob_62a.wav
[OK] Audio/mob_62b.wav
[OK] Audio/mob_62c.wav
[OK] Audio/mob_62d.wav
[OK] Audio/mob_63a.wav
[OK] Audio/mob_63b.wav
[OK] Audio/mob_63c.wav
[OK] Audio/mob_63d.wav
[OK] Audio/mob_63e.wav
[OK] Audio/mob_63f.wav
[OK] Audio/mob_63g.wav
[OK] Audio/mob_63h.wav
[OK] Audio/mob_63i.wav
[OK] Audio/mob_63j.wav
[OK] Audio/mob_66a.wav
[OK] Audio/mob_66b.wav
[OK] Audio/mob_68a.wav
[OK] Audio/mob_68b.wav
[OK] Audio/mob_68c.wav
[OK] Audio/mob_68d.wav
[OK] Audio/mob_70a.wav
[OK] Audio/mob_70b.wav
[OK] Audio/mob_71a.wav
[OK] Audio/mob_71b.wav
[OK] Audio/mob_71c.wav
[OK] Audio/mob_71d.wav
[OK] Audio/mob_71e.wav
[OK] Audio/mob_71f.wav
[OK] Audio/mob_71g.wav
[OK] Audio/mob_71h.wav
[OK] Audio/mob_71i.wav
[OK] Audio/mob_71j.wav
[OK] Audio/mob_71k.wav
[OK] Audio/mob_71l.wav
[OK] Audio/mob_71m.wav
[OK] Audio/mob_71n.wav
[OK] Audio/mob_72a.wav
[OK] Audio/mob_72b.wav
[OK] Audio/mob_72c.wav
[OK] Audio/mob_72d.wav
[OK] Audio/mob_72e.wav
[OK] Audio/mob_72f.wav
[OK] Audio/mob_72g.wav
[OK] Audio/mob_73a.wav
[OK] Audio/mob_73c.wav
[OK] Audio/mob_73d.wav
[OK] Audio/mob_73f.wav
[OK] Audio/mob_73g.wav
[OK] Audio/mob_73i.wav
[OK] Audio/mob_95a.wav
[OK] Audio/mob_96a.wav
[OK] Audio/mob_98a.wav
[OK] Audio/mob_99a.wav
[OK] Audio/mono10.wav
[OK] Audio/mono11.wav
[OK] Audio/mono12.wav
[OK] Audio/mono13.wav
[OK] Audio/mono14.wav
[OK] Audio/mono15.wav
[OK] Audio/mono16.wav
[OK] Audio/mono_1.wav
[OK] Audio/mono_2.wav
[OK] Audio/mono_3.wav
[OK] Audio/mono_4.wav
[OK] Audio/mono_5.wav
[OK] Audio/mono_6.wav
[OK] Audio/mono_7.wav
[OK] Audio/mono_8.wav
[OK] Audio/mono_9.wav
[OK] Audio/pager.wav
[OK] Audio/phil1_2.wav
[OK] Audio/phil1_3.wav
[OK] Audio/phil210.wav
[OK] Audio/phil2_1.wav
[OK] Audio/phil2_2.wav
[OK] Audio/phil2_3.wav
[OK] Audio/phil2_4.wav
[OK] Audio/phil2_5.wav
[OK] Audio/phil2_6.wav
[OK] Audio/phil2_7.wav
[OK] Audio/phil2_8.wav
[OK] Audio/phil2_9.wav
[OK] Audio/phil_1.mp3
[OK] Audio/phil_2.mp3
[OK] Audio/piss_01.wav
[OK] Audio/piss_02.wav
[OK] Audio/piss_03.wav
[OK] Audio/piss_04.wav
[OK] Audio/piss_05.wav
[OK] Audio/piss_06.wav
[OK] Audio/piss_07.wav
[OK] Audio/piss_08.wav
[OK] Audio/piss_09.wav
[OK] Audio/piss_10.wav
[OK] Audio/piss_11.wav
[OK] Audio/piss_12.wav
[OK] Audio/piss_13.wav
[OK] Audio/piss_14.wav
[OK] Audio/piss_15.wav
[OK] Audio/piss_16.wav
[OK] Audio/piss_17.wav
[OK] Audio/piss_18.wav
[OK] Audio/piss_19.wav
[OK] Audio/police.mp3
[OK] Audio/porn1_1.wav
[OK] Audio/porn1_2.wav
[OK] Audio/porn1_3.wav
[OK] Audio/porn1_4.wav
[OK] Audio/porn1_5.wav
[OK] Audio/porn1_6.wav
[OK] Audio/porn1_7.wav
[OK] Audio/porn1_8.wav
[OK] Audio/porn1_9.wav
[OK] Audio/porn3_1.wav
[OK] Audio/porn3_2.wav
[OK] Audio/porn3_3.wav
[OK] Audio/porn3_4.wav
[OK] Audio/porn_1.mp3
[OK] Audio/porn_2.mp3
[OK] Audio/porn_3.mp3
[OK] Audio/porn_4.mp3
[OK] Audio/prn1_10.wav
[OK] Audio/prn1_11.wav
[OK] Audio/prn1_12.wav
[OK] Audio/prn1_13.wav
[OK] Audio/prn1_14.wav
[OK] Audio/prn1_15.wav
[OK] Audio/prn1_16.wav
[OK] Audio/prn1_17.wav
[OK] Audio/prn1_18.wav
[OK] Audio/prn1_19.wav
[OK] Audio/prn1_20.wav
[OK] Audio/prn1_21.wav
[OK] Audio/prn1_3a.wav
[OK] Audio/psych_1.wav
[OK] Audio/psych_2.wav
[OK] Audio/race1.wav
[OK] Audio/race10.wav
[OK] Audio/race11.wav
[OK] Audio/race12.wav
[OK] Audio/race13.wav
[OK] Audio/race14.wav
[OK] Audio/race15.wav
[OK] Audio/race2.wav
[OK] Audio/race3.wav
[OK] Audio/race4.wav
[OK] Audio/race5.wav
[OK] Audio/race6.wav
[OK] Audio/race7.wav
[OK] Audio/race8.wav
[OK] Audio/race9.wav
[OK] Audio/resc_1.wav
[OK] Audio/resc_10.wav
[OK] Audio/resc_1a.mp3
[OK] Audio/resc_2.wav
[OK] Audio/resc_3.wav
[OK] Audio/resc_4.wav
[OK] Audio/resc_5.wav
[OK] Audio/resc_6.wav
[OK] Audio/resc_7.wav
[OK] Audio/resc_8.wav
[OK] Audio/resc_9.wav
[OK] Audio/rok1_1a.wav
[OK] Audio/rok1_1b.wav
[OK] Audio/rok1_5.wav
[OK] Audio/rok1_6.wav
[OK] Audio/rok1_7.wav
[OK] Audio/rok1_8.wav
[OK] Audio/rok1_9.wav
[OK] Audio/rok2_01.wav
[OK] Audio/rok3_1.wav
[OK] Audio/rok3_10.wav
[OK] Audio/rok3_11.wav
[OK] Audio/rok3_12.wav
[OK] Audio/rok3_13.wav
[OK] Audio/rok3_14.wav
[OK] Audio/rok3_15.wav
[OK] Audio/rok3_16.wav
[OK] Audio/rok3_17.wav
[OK] Audio/rok3_18.wav
[OK] Audio/rok3_19.wav
[OK] Audio/rok3_2.wav
[OK] Audio/rok3_20.wav
[OK] Audio/rok3_21.wav
[OK] Audio/rok3_22.wav
[OK] Audio/rok3_23.wav
[OK] Audio/rok3_24.wav
[OK] Audio/rok3_25.wav
[OK] Audio/rok3_26.wav
[OK] Audio/rok3_27.wav
[OK] Audio/rok3_3.wav
[OK] Audio/rok3_4.wav
[OK] Audio/rok3_5.wav
[OK] Audio/rok3_6.wav
[OK] Audio/rok3_62.wav
[OK] Audio/rok3_63.wav
[OK] Audio/rok3_64.wav
[OK] Audio/rok3_65.wav
[OK] Audio/rok3_66.wav
[OK] Audio/rok3_67.wav
[OK] Audio/rok3_68.wav
[OK] Audio/rok3_69.wav
[OK] Audio/rok3_7.wav
[OK] Audio/rok3_70.wav
[OK] Audio/rok3_71.wav
[OK] Audio/rok3_73.wav
[OK] Audio/rok3_8.wav
[OK] Audio/rok3_9.wav
[OK] Audio/rok_1.mp3
[OK] Audio/rok_2.mp3
[OK] Audio/rok_3a.mp3
[OK] Audio/sfx.RAW
[OK] Audio/sfx.SDT
[OK] Audio/shaft01.wav
[OK] Audio/shaft02.wav
[OK] Audio/shaft03.wav
[OK] Audio/shaft04.wav
[OK] Audio/shaft05.wav
[OK] Audio/shaft06.wav
[OK] Audio/shaft07.wav
[OK] Audio/shaft08.wav
[OK] Audio/shark_1.wav
[OK] Audio/shark_2.wav
[OK] Audio/shark_3.wav
[OK] Audio/shark_4.wav
[OK] Audio/shark_5.wav
[OK] Audio/star_1.wav
[OK] Audio/star_2.wav
[OK] Audio/star_3.wav
[OK] Audio/star_4.wav
[OK] Audio/stripa.mp3
[OK] Audio/tax1_1.wav
[OK] Audio/tax1_2.wav
[OK] Audio/tax1_3.wav
[OK] Audio/tax1_4.wav
[OK] Audio/tax1_5.wav
[OK] Audio/tax2_1.wav
[OK] Audio/tax2_2.wav
[OK] Audio/tax2_3.wav
[OK] Audio/tax2_4.wav
[OK] Audio/tax2_5.wav
[OK] Audio/tax2_6.wav
[OK] Audio/tax2_7.wav
[OK] Audio/tax3_1.wav
[OK] Audio/tax3_2.wav
[OK] Audio/tax3_3.wav
[OK] Audio/tax3_4.wav
[OK] Audio/tax3_5.wav
[OK] Audio/tax_1.mp3
[OK] Audio/taxi.mp3
[OK] Audio/tex1_1.wav
[OK] Audio/tex1_2.wav
[OK] Audio/tex1_3.wav
[OK] Audio/tex1_4.wav
[OK] Audio/tex1_5.wav
[OK] Audio/tex1_6.wav
[OK] Audio/tex2_1.wav
[OK] Audio/tex3_1.wav
[OK] Audio/tex3_2.wav
[OK] Audio/tex3_3.wav
[OK] Audio/tex3_4.wav
[OK] Audio/tex3_5.wav
[OK] Audio/tex3_6.wav
[OK] Audio/tex3_7.wav
[OK] Audio/tex3_8.wav
[OK] Audio/tex_1.mp3
[OK] Audio/tex_2.mp3
[OK] Audio/tex_3.mp3
[OK] movies/GTAtitles.mpg
[OK] movies/Logo.mpg
[OK] models/INTRO.TXD
[OK] models/MISC.TXD
[OK] models/fonts.txd
[OK] models/fronten1.txd
[OK] models/fronten2.txd
[OK] models/generic.txd
[OK] models/gta3.dir
[OK] models/gta3.img
[OK] models/hud.txd
[OK] models/particle.txd
[OK] models/generic/air_vlo.DFF
[OK] models/generic/arrow.DFF
[OK] models/generic/player.bmp
[OK] models/generic/wheels.DFF
[OK] models/generic/wheels.TXD
[OK] models/generic/zonecylb.DFF
[OK] models/coll/generic.col
[OK] models/coll/peds.col
[OK] models/coll/vehicles.col
[OK] models/coll/weapons.col
[OK] anim/cuts.dir
[OK] anim/cuts.img
[OK] anim/ped.ifp

[VERIFY] Summary
  Total original files: 1428
  OK: 1428
  Missing: 0
  Mismatched: 0
  Extra: 0
[VERIFY] 100% binary match confirmed.
```

</details>
