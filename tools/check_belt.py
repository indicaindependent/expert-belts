#!/usr/bin/env python3
"""Check a belt the same way PHD Gatlin (0.3.0 and 0.4.0) does before you add it.

Usage:
  python3 tools/check_belt.py my-belt/            a belt folder (belt.json + 14 .pack.json files)
  python3 tools/check_belt.py my-belt.zip         a zip, checked like Add belts checks it
  python3 tools/check_belt.py a/ b/ c.zip         several at once (also checks that no expert ID is used twice)

Exit code 0 = every belt passed. 1 = at least one problem. Standard Python 3 only.

The rules below are copied from the app's loader (harness/phd_host.py load_belt and _check_pack)
and its zip checker (harness/belt_admin.py). Messages in quotes are the app's own words, so what you
see here is what PHD Gatlin would say. Lines starting "warning" do not stop the app from loading
the belt, but they will cause trouble for someone.
"""
import hashlib, io, json, os, re, stat, sys, zipfile

MAX_ZIP_BYTES = 30 * 1024 * 1024
MAX_UNPACKED = 80 * 1024 * 1024
MAX_FILES = 3000
SAFE_PART = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._ -]{0,120}$")
BELT_ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
PACK_NEEDS = ["format", "slot", "title", "purpose", "signals", "scope_in", "scope_out", "brief_md", "fresh_until"]
PACK2_NEEDS = ["cartridge_id", "care_level", "ttl_days", "refreshed_at"]
CARE_LEVELS = ("navigator", "coach", "tool")


class Problem(Exception):
    pass


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check_pack(p, where, warn):
    miss = [k for k in PACK_NEEDS if k not in p]
    if miss: raise Problem(f'"{where}: missing {", ".join(miss)}". Add those fields to the pack file.')
    if p["format"] not in ("pin0-pack/1", "pin0-pack/2"):
        raise Problem(f'"{where}: unknown format {p["format"]!r}". Use "pin0-pack/2".')
    if p["format"] == "pin0-pack/2":
        for k in PACK2_NEEDS:
            if k not in p: raise Problem(f'"{where}: cartridge missing {k}". Every pin0-pack/2 file needs {", ".join(PACK2_NEEDS)}.')
        if p.get("stale_policy", "label") != "label":
            raise Problem(f'"{where}: cartridges never block on age (stale_policy must be label)". Set "stale_policy": "label" or leave it out.')
    if p.get("brief_sha256") and sha(p["brief_md"].encode()) != p["brief_sha256"]:
        raise Problem(f'"{where}: brief_sha256 does not match the brief". You edited brief_md: run tools/make_belt.py again, or delete brief_sha256.')
    # Not checked by the app, but they break routing or answers:
    for k in ("signals", "scope_in", "scope_out"):
        if not isinstance(p[k], list) or not all(isinstance(x, str) for x in p[k]):
            raise Problem(f"{where}: {k} must be a list of short phrases in quotes, like [\"leaky faucet\", \"dripping tap\"]. "
                          "(The app would fail on this when it routes a question.)")
    if not isinstance(p["purpose"], str) or not p["purpose"].strip(): raise Problem(f"{where}: purpose is empty. Write one sentence: what this expert does.")
    if not isinstance(p["brief_md"], str) or len(p["brief_md"].strip()) < 40: warn(f"{where}: brief_md is very short; the expert has almost nothing to work from")
    if not p["signals"]: warn(f"{where}: no signals; this expert can only be found by meaning, never by an exact phrase")
    if p["format"] == "pin0-pack/2":
        if p["care_level"] not in CARE_LEVELS: warn(f"{where}: care_level {p['care_level']!r} is not navigator, coach or tool; the app will treat it as coach")
        try: int(p["ttl_days"])
        except (TypeError, ValueError): raise Problem(f"{where}: ttl_days must be a whole number of days, like 30")
        if not re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})$", str(p["refreshed_at"])):
            raise Problem(f"{where}: refreshed_at must look like 2026-12-29T13:00:00Z")
        if p.get("risk") == "HIGH" and not (p.get("red_flags") and p.get("refer_to")):
            warn(f"{where}: risk is HIGH but red_flags or refer_to is empty; nobody is told when to get a real person")
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(p["fresh_until"])): raise Problem(f"{where}: fresh_until must be a date like 2027-01-28")


def check_folder(folder, label, warn):
    """Mirror of load_belt(folder). Returns (belt_id, [cartridge ids])."""
    bj = os.path.join(folder, "belt.json")
    if not os.path.isfile(bj): raise Problem(f"{label}: no belt.json in this folder")
    raw = open(bj, "rb").read()
    if any(b > 127 for b in raw): warn(f"{label}/belt.json has non-ASCII characters; PHD Gatlin on Windows reads belt.json in the system code page, so keep it plain ASCII")
    try: belt = json.loads(raw)
    except ValueError as e: raise Problem(f"{label}/belt.json is not valid JSON ({e}). A missing comma or quote is the usual cause.")
    if belt.get("format") != "pin0-belt/1": raise Problem(f'"{label}: belt.json is not pin0-belt/1". Set "format": "pin0-belt/1".')
    bid = str(belt.get("belt_id", ""))
    if not BELT_ID.match(bid): raise Problem(f'"belt id {bid!r} is not a plain name". Use lowercase letters, digits and dashes, like "kitchen-basics".')
    if "title" not in belt: raise Problem(f"{label}/belt.json has no title. (The app would fail with: 'title')")
    cs = belt.get("cartridges", [])
    if len(cs) != 14: raise Problem(f'"{label}: a belt holds exactly 14 cartridges" (this one lists {len(cs)}).')
    ids, slots = [], []
    for ent in cs:
        for k in ("cartridge_id", "slot", "sha256"):
            if k not in ent: raise Problem(f"{label}/belt.json: an entry is missing {k}. (The app would fail with: '{k}')")
        path = os.path.join(folder, ent["cartridge_id"] + ".pack.json")
        shown = f"{label}/{ent['cartridge_id']}.pack.json"
        if not os.path.isfile(path): raise Problem(f"{shown}: file not found. belt.json names it, so the file must be in the same folder with exactly that name.")
        fb = open(path, "rb").read()
        if sha(fb) != ent["sha256"]: raise Problem(f'"{shown}: file does not match the belt\'s SHA-256 (changed or corrupt)". If you changed it on purpose, run tools/make_belt.py to refresh the hashes.')
        try: p = json.loads(fb)
        except ValueError as e: raise Problem(f"{shown} is not valid JSON ({e})")
        check_pack(p, shown, warn)
        if p.get("cartridge_id") != ent["cartridge_id"] or p["slot"] != ent["slot"]:
            raise Problem(f'"{shown}: slot or ID differs from belt.json". The pack says slot {p["slot"]!r}, ID {p.get("cartridge_id")!r}; belt.json says slot {ent["slot"]!r}, ID {ent["cartridge_id"]!r}.')
        ids.append(ent["cartridge_id"]); slots.append(ent["slot"])
    if len(set(ids)) != 14: raise Problem(f"{label}: the same expert ID appears twice in belt.json. (The app would refuse with: 'the same cartridge is loaded twice')")
    if len(set(slots)) != 14: warn(f"{label}: two experts share a slot number; use 01 to 14 once each")
    return bid, ids


def check_zip(path, warn):
    """Mirror of install_zip(): size, names, links, unpacked size, belt.json roots, then each belt."""
    blob = open(path, "rb").read()
    if len(blob) > MAX_ZIP_BYTES: raise Problem('"The file is larger than 30 MB."')
    try: z = zipfile.ZipFile(io.BytesIO(blob))
    except zipfile.BadZipFile: raise Problem('"That file is not a zip."')
    infos = z.infolist()
    if len(infos) > MAX_FILES: raise Problem('"The zip has too many files." (the limit is 3,000)')
    total = 0
    for i in infos:
        n = i.filename
        if "\\" in n or n.startswith("/") or re.match(r"^[A-Za-z]:", n): raise Problem(f'"The zip has an unsafe path, so nothing was added." ({n})')
        parts = [p for p in n.rstrip("/").split("/")]
        if any(p in (".", "..") or not SAFE_PART.match(p) for p in parts):
            raise Problem(f'"The zip has an unsafe path, so nothing was added." ({n}: names must start with a letter or digit and use only letters, digits, dot, dash, underscore and space)')
        mode = stat.S_IFMT(i.external_attr >> 16)
        if mode and mode not in (stat.S_IFREG, stat.S_IFDIR): raise Problem(f'"The zip contains a link or special file, so nothing was added." ({n})')
        total += i.file_size
        if total > MAX_UNPACKED: raise Problem('"The zip unpacks to more than 80 MB, so nothing was added."')
    roots = sorted({os.path.dirname(i.filename.rstrip("/")) for i in infos if i.filename.rstrip("/").split("/")[-1] == "belt.json"})
    if not roots: raise Problem('"No belt.json found in the zip."')
    import tempfile, shutil
    stage = tempfile.mkdtemp(prefix="belt-check-")
    try:
        z.extractall(stage)
        found = []
        for r in roots:
            folder = os.path.join(stage, *r.split("/")) if r else stage
            try: found.append(check_folder(folder, r or "zip root", warn))
            except Problem as e: raise Problem(f"{r or 'zip root'}: {e}")
        bids = [b for b, _ in found]
        if len(set(bids)) != len(bids): raise Problem('"The zip has two belts with the same id."')
        return found
    finally:
        shutil.rmtree(stage, ignore_errors=True)


def main(args):
    if not args or args[0] in ("-h", "--help"): print(__doc__.strip()); return 2
    ok, seen, warns = True, {}, []
    for a in args:
        def warn(m): warns.append(m); print(f"  warning: {m}")
        targets = []
        if a.lower().endswith(".zip"): kind = "zip"
        elif os.path.isfile(os.path.join(a, "belt.json")): kind = "folder"
        elif os.path.isdir(a) and any(os.path.isfile(os.path.join(a, d, "belt.json")) for d in os.listdir(a)): kind = "parent"
        else: print(f"FAIL {a}: not a .zip and no belt.json found"); ok = False; continue
        try:
            if kind == "zip": found = check_zip(a, warn)
            elif kind == "folder": found = [check_folder(a, os.path.basename(os.path.normpath(a)), warn)]
            else: found = [check_folder(os.path.join(a, d), d, warn) for d in sorted(os.listdir(a)) if os.path.isfile(os.path.join(a, d, "belt.json"))]
        except Problem as e:
            print(f"FAIL {a}: {e}"); ok = False; continue
        except (OSError, KeyError, TypeError, ValueError) as e:
            print(f"FAIL {a}: could not read it ({type(e).__name__}: {e})"); ok = False; continue
        for bid, ids in found:
            for cid in ids:
                if cid in seen and seen[cid] != bid:
                    print(f"FAIL {a}: expert ID {cid!r} is in both {seen[cid]!r} and {bid!r}. PHD Gatlin will not load two experts with one ID "
                          "('the same cartridge is loaded twice'), so pick a different ID."); ok = False
                seen.setdefault(cid, bid)
            print(f"PASS {a}: belt {bid!r}, 14 experts")
    print(("All belts passed." if ok else "Some belts failed. Fix the first FAIL line above, then run this again.")
          + (f" {len(warns)} warning(s)." if warns else ""))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
