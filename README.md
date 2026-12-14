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
