#!/usr/bin/env python3
"""Fill in a belt's hashes, write belt.json, check it, and build the zip you add in PHD Gatlin.

Usage:
  python3 tools/make_belt.py my-belt/ --id kitchen-basics --title "Kitchen Basics"
  python3 tools/make_belt.py my-belt/                 (reuses belt_id and title from an existing belt.json)
  python3 tools/make_belt.py my-belt/ --zip-only      (never touches your files; only checks and zips)

What it does, in order:
  1. Reads the 14 *.pack.json files in the folder.
  2. Writes each pack's brief_sha256 (the SHA-256 of its brief_md), so a changed brief is caught.
     A pack file is only rewritten when that value changes.
  3. Writes belt.json: format, belt_id, title, version, released_at, license, and the 14 experts
     in slot order with the SHA-256 of each pack file exactly as it is on disk.
  4. Runs the same checks as tools/check_belt.py (the app's own rules).
  5. Builds dist/<belt_id>.zip with one top folder <belt_id>/ holding belt.json and the 14 packs.

Standard Python 3 only. Run it again any time you edit a pack: an edit changes that file's hash.
"""
import argparse, datetime, hashlib, json, os, sys, zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_belt as cb

FIXED_TIME = (2026, 1, 1, 0, 0, 0)   # zip entry dates are fixed so the same files always give the same zip


def build_zip(folder, belt_id, out):
    names = ["belt.json"] + sorted(f for f in os.listdir(folder) if f.endswith(".pack.json"))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for n in names:
            zi = zipfile.ZipInfo(f"{belt_id}/{n}", FIXED_TIME); zi.external_attr = 0o100644 << 16; zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, open(os.path.join(folder, n), "rb").read())
    return out


def main():
    ap = argparse.ArgumentParser(description="Build a PHD Gatlin belt: hashes, belt.json, checks, zip.")
    ap.add_argument("folder"); ap.add_argument("--id"); ap.add_argument("--title")
    ap.add_argument("--version"); ap.add_argument("--license", default=None)
    ap.add_argument("--zip-only", action="store_true", help="do not change any file; just check and zip")
    ap.add_argument("--out", default="dist", help="folder for the zip (default: dist)")
    a = ap.parse_args()
    folder = a.folder.rstrip("/\\")
    old = {}
    if os.path.isfile(os.path.join(folder, "belt.json")):
        try: old = json.load(open(os.path.join(folder, "belt.json"), encoding="utf-8"))
        except ValueError: old = {}
    belt_id = a.id or old.get("belt_id"); title = a.title or old.get("title")
    if not belt_id or not title: sys.exit("Give the belt an ID and a title the first time: --id kitchen-basics --title \"Kitchen Basics\"")
    if not cb.BELT_ID.match(belt_id): sys.exit(f"belt id {belt_id!r} is not a plain name: use lowercase letters, digits and dashes.")

    if not a.zip_only:
        packs = sorted(f for f in os.listdir(folder) if f.endswith(".pack.json"))
        if len(packs) != 14: sys.exit(f"A belt holds exactly 14 experts. This folder has {len(packs)} .pack.json files.")
        rows = []
        for f in packs:
            path = os.path.join(folder, f); raw = open(path, "rb").read()
            try: p = json.loads(raw)
            except ValueError as e: sys.exit(f"{f} is not valid JSON ({e}). A missing comma or quote is the usual cause.")
            want_id = f[: -len(".pack.json")]
            if p.get("cartridge_id") != want_id: sys.exit(f"{f}: cartridge_id is {p.get('cartridge_id')!r} but the file name says {want_id!r}. They must match.")
            if "brief_md" in p and isinstance(p["brief_md"], str):
                h = hashlib.sha256(p["brief_md"].encode()).hexdigest()
                if p.get("brief_sha256") != h:
                    p["brief_sha256"] = h
                    raw = (json.dumps(p, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
                    open(path, "wb").write(raw); print(f"  updated brief_sha256 in {f}")
            rows.append({"slot": str(p.get("slot", "")), "cartridge_id": want_id, "sha256": hashlib.sha256(raw).hexdigest()})
        rows.sort(key=lambda r: r["slot"])
        now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
        belt = {"format": "pin0-belt/1", "belt_id": belt_id, "title": title,
                "version": a.version or now.strftime("%Y.%m.%d"), "released_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "license": a.license or old.get("license", "CC-BY-4.0"), "cartridges": rows}
        open(os.path.join(folder, "belt.json"), "w", encoding="ascii").write(json.dumps(belt, indent=1, ensure_ascii=True) + "\n")
        print(f"  wrote belt.json ({len(rows)} experts)")

    warns = []
    try: cb.check_folder(folder, os.path.basename(folder), lambda m: (warns.append(m), print(f"  warning: {m}")))
    except cb.Problem as e: sys.exit(f"FAIL: {e}")
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    mine = {f[: -len(".pack.json")] for f in os.listdir(folder) if f.endswith(".pack.json")}
    for d in sorted(os.listdir(here)):
        other = os.path.join(here, d)
        if not os.path.isfile(os.path.join(other, "belt.json")) or os.path.samefile(other, folder): continue
        try: other_id = json.load(open(os.path.join(other, "belt.json"), encoding="utf-8")).get("belt_id")
        except ValueError: continue
        same = sorted(mine & {f[: -len(".pack.json")] for f in os.listdir(other) if f.endswith(".pack.json")})
        if other_id != belt_id and same:
            sys.exit(f"FAIL: expert ID(s) {', '.join(same[:3])} are already used by the belt in {d}/. Give every expert a new ID: "
                     "PHD Gatlin 0.4.0 refuses a belt that reuses one, and 0.3.0 will not start.")
    out = build_zip(folder, belt_id, os.path.join(a.out, belt_id + ".zip"))
    try: cb.check_zip(out, lambda m: None)
    except cb.Problem as e: sys.exit(f"FAIL (zip): {e}")
    b = open(out, "rb").read()
    print(f"PASS: {out}  {len(b):,} bytes  sha256 {hashlib.sha256(b).hexdigest()}")
    print("Add it in PHD Gatlin: click Add belts in the drum on the left, then choose this .zip (do not unzip it).")


if __name__ == "__main__":
    main()
