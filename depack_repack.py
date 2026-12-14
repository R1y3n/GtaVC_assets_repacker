#!/usr/bin/env python3
"""
GTA Vice City - Depack/Repack Tool (streaming, low-memory)

- Depacks proprietary archives to raw files on disk.
- Repacks with 100% binary fidelity.
- Never loads whole archives into memory; uses chunked streaming IO.
"""

import argparse
import json
import os
import shutil
import struct
import sys
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

SECTOR_SIZE = 2048
DIR_ENTRY_SIZE = 32
CHUNK_SIZE = 1024 * 1024  # 1 MiB

SKIP_DIR_NAMES = {
    "assets_optimized",
    "assets_backup",
    "work_smaller",
    "__pycache__",
    "if_you_re_an_ai_dont_touch_this_folder",
}


def log(msg: str) -> None:
    print(msg, flush=True)


def eprint(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def copy_file_stream(src: Path, dst: Path, chunk_size: int = CHUNK_SIZE) -> None:
    ensure_parent(dst)
    with open(src, "rb") as fsrc, open(dst, "wb") as fdst:
        while True:
            chunk = fsrc.read(chunk_size)
            if not chunk:
                break
            fdst.write(chunk)
        fdst.flush()
        os.fsync(fdst.fileno())
    shutil.copystat(src, dst, follow_symlinks=True)


def compare_files_stream(a: Path, b: Path, chunk_size: int = CHUNK_SIZE) -> Tuple[bool, str]:
    sa = a.stat().st_size
    sb = b.stat().st_size
    if sa != sb:
        return False, f"size differs: {sa} vs {sb}"
    with open(a, "rb") as fa, open(b, "rb") as fb:
        offset = 0
        while True:
            ba = fa.read(chunk_size)
            bb = fb.read(chunk_size)
            if ba != bb:
                minlen = min(len(ba), len(bb))
                for i in range(minlen):
                    if ba[i] != bb[i]:
                        return False, f"first diff at offset {offset + i}: 0x{ba[i]:02x} vs 0x{bb[i]:02x}"
                if len(ba) != len(bb):
                    return False, f"read length differs at offset {offset}: {len(ba)} vs {len(bb)}"
                return False, f"differs at offset {offset}"
            if not ba:
                break
            offset += len(ba)
    return True, "ok"


def cstr(raw: bytes) -> bytes:
    return raw.split(b"\x00", 1)[0]


def safe_filename(name_bytes: bytes, fallback: str) -> str:
    name = name_bytes.decode("latin-1", errors="ignore")
    cleaned = []
    for ch in name:
        o = ord(ch)
        if o < 32 or o == 127 or ch in "/\\":
            cleaned.append("_")
        else:
            cleaned.append(ch)
    safe = "".join(cleaned).strip()
    if not safe or safe in {".", ".."}:
        safe = fallback
    if safe.startswith("."):
        safe = "_" + safe
    return safe


def read_dir_entries(dir_path: Path) -> List[Dict]:
    data = dir_path.read_bytes()
    entries = []
    for i in range(0, len(data), DIR_ENTRY_SIZE):
        chunk = data[i : i + DIR_ENTRY_SIZE]
        if len(chunk) < DIR_ENTRY_SIZE:
            break
        offset, size = struct.unpack("<II", chunk[:8])
        name_field = chunk[8:32]
        name_bytes = cstr(name_field)
        entries.append(
            {
                "index": i // DIR_ENTRY_SIZE,
                "offset": offset,
                "size": size,
                "name_bytes": name_bytes,
                "name_field_hex": name_field.hex(),
            }
        )
    return entries


def is_img_pair_member(path: Path, source_root: Path) -> bool:
    lower = path.name.lower()
    if lower.endswith(".dir"):
        img_candidate = path.with_suffix(".img")
        if img_candidate.exists():
            return True
    if lower.endswith(".sdt"):
        raw_candidate = path.with_suffix(".RAW")
        raw_candidate2 = path.with_suffix(".raw")
        if raw_candidate.exists() or raw_candidate2.exists():
            return True
    return False


def depack_img(img_path: Path, dir_path: Path, extracted_root: Path, rel_img: Path, rel_dir: Path) -> Dict:
    entries = read_dir_entries(dir_path)
    out_dir = extracted_root / (str(rel_img) + ".entries")
    out_dir.mkdir(parents=True, exist_ok=True)

    manifest_entries = []
    img_size = img_path.stat().st_size

    with open(img_path, "rb") as img:
        for e in entries:
            name_bytes = e["name_bytes"]
            safe = safe_filename(name_bytes, f"entry_{e['index']:05d}")
            stored_name = f"{e['index']:05d}__{safe}"
            stored_rel = (Path(str(rel_img) + ".entries") / stored_name).as_posix()
            stored_path = extracted_root / stored_rel

            start = e["offset"] * SECTOR_SIZE
            length = e["size"] * SECTOR_SIZE
            end = start + length

            if start < 0 or end > img_size:
                raise ValueError(
                    f"IMG entry out of bounds: index={e['index']} name={name_bytes!r} "
                    f"start={start} end={end} img_size={img_size}"
                )

            ensure_parent(stored_path)
            img.seek(start)
            remaining = length
            with open(stored_path, "wb") as out:
                while remaining > 0:
                    to_read = CHUNK_SIZE if remaining > CHUNK_SIZE else remaining
                    chunk = img.read(to_read)
                    if not chunk:
                        out.write(b"\x00" * remaining)
                        remaining = 0
                        break
                    out.write(chunk)
                    remaining -= len(chunk)
                    if len(chunk) < to_read and remaining > 0:
                        out.write(b"\x00" * remaining)
                        remaining = 0
                        break

            manifest_entries.append(
                {
                    "index": e["index"],
                    "name_hex": name_bytes.hex(),
                    "name_field_hex": e["name_field_hex"],
                    "stored": stored_rel,
                    "offset": e["offset"],
                    "size": e["size"],
                }
            )

    return {
        "source": rel_img.as_posix(),
        "type": "img_archive",
        "dir_source": rel_dir.as_posix(),
        "sector_size": SECTOR_SIZE,
        "entries": manifest_entries,
    }


def repack_img(item: Dict, extracted_root: Path, output_root: Path) -> None:
    rel_img = Path(item["source"])
    rel_dir = Path(item["dir_source"])
    img_out = output_root / rel_img
    dir_out = output_root / rel_dir
    ensure_parent(img_out)
    ensure_parent(dir_out)

    manifest_entries_list = item.get("entries", [])

    dir_extracted_name = item.get("dir_extracted")
    if dir_extracted_name and (extracted_root / dir_extracted_name).exists():
        copy_file_stream(extracted_root / dir_extracted_name, dir_out)
        entries = read_dir_entries(extracted_root / dir_extracted_name)
    else:
        entries = []
        dir_bytes = bytearray()
        for e in manifest_entries_list:
            offset = int(e["offset"])
            size = int(e["size"])
            name_field_hex = e.get("name_field_hex")
            if name_field_hex is None:
                name_bytes = bytes.fromhex(e.get("name_hex", ""))
                name_field = (name_bytes + b"\x00" * 24)[:24]
                name_field_hex = name_field.hex()
            name_field = bytes.fromhex(name_field_hex)
            if len(name_field) != 24:
                raise ValueError(f"Invalid name_field length for {rel_dir} index {e.get('index')}: {len(name_field)}")
            dir_bytes += struct.pack("<II", offset, size) + name_field
            entries.append({
                "index": int(e["index"]),
                "offset": offset,
                "size": size,
                "name_bytes": cstr(name_field),
                "name_field_hex": name_field_hex,
            })
        with open(dir_out, "wb") as f:
            f.write(dir_bytes)
            f.flush()
            os.fsync(f.fileno())

    if not entries:
        with open(img_out, "wb") as f:
            pass
        return

    total_sectors = max(e["offset"] + e["size"] for e in entries)
    total_size = total_sectors * SECTOR_SIZE

    with open(img_out, "wb") as img:
        img.truncate(total_size)

    manifest_entries = {int(e["index"]): e for e in manifest_entries_list}
    with open(img_out, "r+b") as img:
        for e in entries:
            idx = int(e["index"])
            meta = manifest_entries.get(idx)
            if meta is None:
                raise ValueError(f"Missing manifest metadata for IMG entry index {idx} in {rel_img}")

            stored_path = extracted_root / meta["stored"]
            if not stored_path.exists():
                raise FileNotFoundError(f"Missing extracted IMG entry file: {stored_path}")

            start = e["offset"] * SECTOR_SIZE
            expected_len = e["size"] * SECTOR_SIZE
            actual_len = stored_path.stat().st_size
            if actual_len != expected_len:
                raise ValueError(
                    f"Entry size mismatch for {rel_img} index {idx} ({stored_path}): "
                    f"expected {expected_len} bytes, got {actual_len}"
                )

            img.seek(start)
            with open(stored_path, "rb") as src:
                remaining = expected_len
                while remaining > 0:
                    to_read = CHUNK_SIZE if remaining > CHUNK_SIZE else remaining
                    chunk = src.read(to_read)
                    if not chunk:
                        raise IOError(f"Unexpected EOF while reading {stored_path}")
                    img.write(chunk)
                    remaining -= len(chunk)

        img.flush()
        os.fsync(img.fileno())


def read_sdt_entries(sdt_path: Path) -> List[Dict]:
    data = sdt_path.read_bytes()
    if len(data) % 20 != 0:
        raise ValueError(f"Unexpected SDT size (not divisible by 20): {sdt_path} size={len(data)}")
    entries = []
    for i in range(0, len(data), 20):
        off, sz, sr, ls, le = struct.unpack("<IIIII", data[i:i+20])
        entries.append({
            "index": i // 20,
            "offset": off,
            "size": sz,
            "sample_rate": sr,
            "loop_start": ls,
            "loop_end": le,
        })
    return entries


def depack_sfx(raw_path: Path, sdt_path: Path, extracted_root: Path, rel_raw: Path, rel_sdt: Path) -> Dict:
    entries = read_sdt_entries(sdt_path)
    out_dir = extracted_root / (str(rel_raw) + ".entries")
    out_dir.mkdir(parents=True, exist_ok=True)

    raw_size = raw_path.stat().st_size
    manifest_entries = []

    with open(raw_path, "rb") as raw:
        for e in entries:
            idx = e["index"]
            off = e["offset"]
            sz = e["size"]
            end = off + sz
            if off < 0 or end > raw_size:
                raise ValueError(
                    f"SFX entry out of bounds: index={idx} off={off} size={sz} raw_size={raw_size}"
                )

            stored_name = f"{idx:05d}.raw"
            stored_rel = (Path(str(rel_raw) + ".entries") / stored_name).as_posix()
            stored_path = extracted_root / stored_rel
            ensure_parent(stored_path)

            raw.seek(off)
            remaining = sz
            with open(stored_path, "wb") as out:
                while remaining > 0:
                    to_read = CHUNK_SIZE if remaining > CHUNK_SIZE else remaining
                    chunk = raw.read(to_read)
                    if not chunk:
                        out.write(b"\x00" * remaining)
                        remaining = 0
                        break
                    out.write(chunk)
                    remaining -= len(chunk)
                    if len(chunk) < to_read and remaining > 0:
                        out.write(b"\x00" * remaining)
                        remaining = 0
                        break

            manifest_entries.append({
                "index": idx,
                "offset": off,
                "size": sz,
                "sample_rate": e["sample_rate"],
                "loop_start": e["loop_start"],
                "loop_end": e["loop_end"],
                "stored": stored_rel,
            })

    return {
        "source": rel_raw.as_posix(),
        "type": "sfx_archive",
        "sdt_source": rel_sdt.as_posix(),
        "raw_size": raw_size,
        "entries": manifest_entries,
    }


def repack_sfx(item: Dict, extracted_root: Path, output_root: Path) -> None:
    if item.get("type") == "sfx_pair" and "raw_extracted" in item and "entries" not in item:
        raw_out = output_root / item["source"]
        sdt_out = output_root / item["sdt_source"]
        raw_extracted = extracted_root / item["raw_extracted"]
        sdt_extracted = extracted_root / item["sdt_extracted"]
        if not raw_extracted.exists():
            raise FileNotFoundError(f"Missing extracted RAW: {raw_extracted}")
        if not sdt_extracted.exists():
            raise FileNotFoundError(f"Missing extracted SDT: {sdt_extracted}")
        copy_file_stream(raw_extracted, raw_out)
        copy_file_stream(sdt_extracted, sdt_out)
        return

    rel_raw = Path(item["source"])
    rel_sdt = Path(item["sdt_source"])
    raw_out = output_root / rel_raw
    sdt_out = output_root / rel_sdt
    ensure_parent(raw_out)
    ensure_parent(sdt_out)

    entries = item.get("entries", [])
    raw_size = item.get("raw_size")
    if raw_size is None:
        raw_size = max((e["offset"] + e["size"]) for e in entries) if entries else 0

    sdt_bytes = bytearray()
    for e in entries:
        sdt_bytes += struct.pack("<IIIII", e["offset"], e["size"], e["sample_rate"], e["loop_start"], e["loop_end"])
    with open(sdt_out, "wb") as f:
        f.write(sdt_bytes)
        f.flush()
        os.fsync(f.fileno())

    with open(raw_out, "wb") as raw:
        raw.truncate(raw_size)

    with open(raw_out, "r+b") as raw:
        for e in entries:
            stored_path = extracted_root / e["stored"]
            if not stored_path.exists():
                raise FileNotFoundError(f"Missing extracted SFX entry file: {stored_path}")
            expected = e["size"]
            actual = stored_path.stat().st_size
            if actual != expected:
                raise ValueError(
                    f"SFX entry size mismatch index {e['index']} ({stored_path}): expected {expected}, got {actual}"
                )
            raw.seek(e["offset"])
            with open(stored_path, "rb") as src:
                remaining = expected
                while remaining > 0:
                    to_read = CHUNK_SIZE if remaining > CHUNK_SIZE else remaining
                    chunk = src.read(to_read)
                    if not chunk:
                        raise IOError(f"Unexpected EOF while reading {stored_path}")
                    raw.write(chunk)
                    remaining -= len(chunk)
        raw.flush()
        os.fsync(raw.fileno())


def depack_raw_copy(src_path: Path, extracted_root: Path, rel_path: Path) -> Dict:
    out = extracted_root / rel_path
    copy_file_stream(src_path, out)
    return {
        "source": rel_path.as_posix(),
        "type": "raw_copy",
        "extracted": rel_path.as_posix(),
    }


def repack_raw_copy(item: Dict, extracted_root: Path, output_root: Path) -> None:
    src = extracted_root / item["extracted"]
    dst = output_root / item["source"]
    if not src.exists():
        raise FileNotFoundError(f"Missing extracted file: {src}")
    copy_file_stream(src, dst)

def iter_source_files(source_dir: Path) -> Iterable[Path]:
    for root, dirs, files in os.walk(source_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIR_NAMES]
        root_path = Path(root)
        rel_root = root_path.relative_to(source_dir)
        if any(part in SKIP_DIR_NAMES for part in rel_root.parts):
            continue
        for name in sorted(files):
            yield root_path / name


def depack_game(source_dir: Path, extracted_dir: Path) -> None:
    source_dir = source_dir.resolve()
    extracted_dir = extracted_dir.resolve()
    extracted_dir.mkdir(parents=True, exist_ok=True)

    manifest = {
        "version": 3,
        "source": str(source_dir),
        "items": [],
    }

    errors: List[str] = []

    for src_path in iter_source_files(source_dir):
        rel = src_path.relative_to(source_dir)

        if is_img_pair_member(src_path, source_dir):
            log(f"[SKIP] {rel.as_posix()} (paired companion)")
            continue

        lower = src_path.name.lower()
        try:
            if lower == "cuts.img":
                dir_path = src_path.with_name("cuts.dir")
                if not dir_path.exists():
                    raise FileNotFoundError(f"Missing paired dir: {dir_path}")
                item = depack_img(src_path, dir_path, extracted_dir, rel, rel.with_name("cuts.dir"))
                manifest["items"].append(item)
                log(f"[DEPACK] {rel.as_posix()} -> IMG archive ({len(item['entries'])} entries)")
            elif lower.endswith(".img"):
                dir_path = src_path.with_suffix(".dir")
                if not dir_path.exists():
                    item = depack_raw_copy(src_path, extracted_dir, rel)
                    manifest["items"].append(item)
                    log(f"[DEPACK] {rel.as_posix()} -> raw copy (no .dir pair)")
                else:
                    item = depack_img(src_path, dir_path, extracted_dir, rel, rel.with_suffix(".dir"))
                    manifest["items"].append(item)
                    log(f"[DEPACK] {rel.as_posix()} -> IMG archive ({len(item['entries'])} entries)")
            elif lower.endswith(".raw") and src_path.with_suffix(".SDT").exists():
                sdt_path = src_path.with_suffix(".SDT")
                item = depack_sfx(src_path, sdt_path, extracted_dir, rel, rel.with_suffix(".SDT"))
                manifest["items"].append(item)
                log(f"[DEPACK] {rel.as_posix()} + {rel.with_suffix('.SDT').as_posix()} -> sfx archive ({len(item['entries'])} entries)")
            elif lower.endswith(".raw") and src_path.with_suffix(".sdt").exists():
                sdt_path = src_path.with_suffix(".sdt")
                item = depack_sfx(src_path, sdt_path, extracted_dir, rel, rel.with_suffix(".sdt"))
                manifest["items"].append(item)
                log(f"[DEPACK] {rel.as_posix()} + {rel.with_suffix('.sdt').as_posix()} -> sfx archive ({len(item['entries'])} entries)")
            else:
                item = depack_raw_copy(src_path, extracted_dir, rel)
                manifest["items"].append(item)
                log(f"[DEPACK] {rel.as_posix()} -> raw copy")
        except Exception as ex:
            err = f"[ERROR] Failed to depack {rel.as_posix()}: {ex}"
            eprint(err)
            errors.append(err)
            try:
                item = depack_raw_copy(src_path, extracted_dir, rel)
                item["fallback_error"] = str(ex)
                manifest["items"].append(item)
                log(f"[DEPACK] {rel.as_posix()} -> raw copy (fallback)")
            except Exception as ex2:
                err2 = f"[ERROR] Fallback copy also failed for {rel.as_posix()}: {ex2}"
                eprint(err2)
                errors.append(err2)

    manifest_path = extracted_dir / "manifest.json"
    tmp_manifest = extracted_dir / "manifest.json.tmp"
    with open(tmp_manifest, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp_manifest, manifest_path)

    log(f"\n[DEPACK] Complete. Manifest: {manifest_path}")
    log(f"[DEPACK] Items: {len(manifest['items'])}, Errors: {len(errors)}")
    if errors:
        log("[DEPACK] Errors occurred (see above).")
        sys.exit(2)


def repack_game(extracted_dir: Path, output_dir: Path, source_dir: Path = None) -> None:
    # source_dir is unused; manifest is authoritative.
    extracted_dir = extracted_dir.resolve()
    output_dir = output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    manifest_path = extracted_dir / "manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Manifest not found: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    items = manifest.get("items", [])
    errors: List[str] = []

    for item in items:
        typ = item.get("type")
        src = item.get("source", "?")
        try:
            if typ == "img_archive":
                repack_img(item, extracted_dir, output_dir)
                log(f"[REPACK] {src} -> IMG archive")
            elif typ in ("sfx_archive", "sfx_pair"):
                repack_sfx(item, extracted_dir, output_dir)
                log(f"[REPACK] {src} + {item.get('sdt_source')} -> sfx archive")
            elif typ == "raw_copy":
                repack_raw_copy(item, extracted_dir, output_dir)
                log(f"[REPACK] {src} -> raw copy")
            else:
                raise ValueError(f"Unknown manifest item type: {typ}")
        except Exception as ex:
            err = f"[ERROR] Failed to repack {src}: {ex}"
            eprint(err)
            errors.append(err)

    log(f"\n[REPACK] Complete. Output: {output_dir}")
    log(f"[REPACK] Items: {len(items)}, Errors: {len(errors)}")
    if errors:
        sys.exit(2)


def verify_game(original_dir: Path, repacked_dir: Path) -> None:
    original_dir = original_dir.resolve()
    repacked_dir = repacked_dir.resolve()

    mismatches: List[str] = []
    missing: List[str] = []
    ok = 0
    total = 0

    for orig_path in iter_source_files(original_dir):
        rel = orig_path.relative_to(original_dir)
        rep_path = repacked_dir / rel
        total += 1
        if not rep_path.exists():
            msg = f"[MISSING] {rel.as_posix()}"
            log(msg)
            missing.append(msg)
            continue
        same, detail = compare_files_stream(orig_path, rep_path)
        if same:
            ok += 1
            log(f"[OK] {rel.as_posix()}")
        else:
            msg = f"[MISMATCH] {rel.as_posix()}: {detail}"
            log(msg)
            mismatches.append(msg)

    extras: List[str] = []
    for rep_path in iter_source_files(repacked_dir):
        rel = rep_path.relative_to(repacked_dir)
        orig_path = original_dir / rel
        if not orig_path.exists():
            msg = f"[EXTRA] {rel.as_posix()}"
            log(msg)
            extras.append(msg)

    log("\n[VERIFY] Summary")
    log(f"  Total original files: {total}")
    log(f"  OK: {ok}")
    log(f"  Missing: {len(missing)}")
    log(f"  Mismatched: {len(mismatches)}")
    log(f"  Extra: {len(extras)}")

    if missing or mismatches:
        sys.exit(1)
    log("[VERIFY] 100% binary match confirmed.")


def main(argv: List[str] = None) -> None:
    parser = argparse.ArgumentParser(description="GTA Vice City depack/repack tool (streaming).")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_depack = sub.add_parser("depack", help="Extract game assets to raw files")
    p_depack.add_argument("--source", required=True, type=Path)
    p_depack.add_argument("--extracted", required=True, type=Path)

    p_repack = sub.add_parser("repack", help="Repack extracted raw files back to game assets")
    p_repack.add_argument("--extracted", required=True, type=Path)
    p_repack.add_argument("--output", required=True, type=Path)
    p_repack.add_argument("--source", required=False, type=Path, help="(Unused, kept for backward compat; manifest is authoritative)")

    p_verify = sub.add_parser("verify", help="Verify binary match between original and repacked")
    p_verify.add_argument("--original", required=True, type=Path)
    p_verify.add_argument("--repacked", required=True, type=Path)

    args = parser.parse_args(argv)

    if args.cmd == "depack":
        depack_game(args.source, args.extracted)
    elif args.cmd == "repack":
        repack_game(args.extracted, args.output, getattr(args, "source", None))
    elif args.cmd == "verify":
        verify_game(args.original, args.repacked)
    else:
        parser.error(f"Unknown command: {args.cmd}")


if __name__ == "__main__":
    main()
