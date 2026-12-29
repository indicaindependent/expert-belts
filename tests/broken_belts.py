"""Twelve broken belts, each built from template-belt. check_belt.py must refuse every one with the
same message PHD Gatlin shows, and must pass the unbroken template. Run: python3 tests/broken_belts.py"""
import hashlib, json, os, subprocess, sys, tempfile, zipfile

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools")); import make_belt
TMP = tempfile.mkdtemp(); GOOD = os.path.join(TMP, "good.zip")
make_belt.build_zip(os.path.join(ROOT, "template-belt"), "board-game-night", GOOD)
P = "board-game-night/"

def files():
    z = zipfile.ZipFile(GOOD); return {i.filename: z.read(i) for i in z.infolist()}
def pack(f, cid, fn):
    p = json.loads(f[P + cid + ".pack.json"]); fn(p); f[P + cid + ".pack.json"] = json.dumps(p, indent=1).encode(); return f
def belt(f, fn):
    b = json.loads(f[P + "belt.json"]); fn(b); f[P + "belt.json"] = json.dumps(b).encode(); return f
def rehash(f):
    return belt(f, lambda b: [e.update(sha256=hashlib.sha256(f[P + e["cartridge_id"] + ".pack.json"]).hexdigest()) for e in b["cartridges"]])

CASES = {
    "thirteen experts": (lambda f: belt(f, lambda b: b.update(cartridges=b["cartridges"][:13])), "a belt holds exactly 14 cartridges"),
    "pack edited, not rebuilt": (lambda f: pack(f, "game-picker", lambda p: p.update(purpose="changed")), "file does not match the belt's SHA-256 (changed or corrupt)"),
    "missing purpose": (lambda f: rehash(pack(f, "kids-games", lambda p: p.pop("purpose"))), "missing purpose"),
    "stale brief_sha256": (lambda f: rehash(pack(f, "house-rules", lambda p: p.update(brief_md=p["brief_md"] + "x"))), "brief_sha256 does not match the brief"),
    "slot differs from belt.json": (lambda f: rehash(pack(f, "scorekeeping", lambda p: p.update(slot="15"))), "slot or ID differs from belt.json"),
    "belt id with capitals": (lambda f: belt(f, lambda b: b.update(belt_id="Board Game Night")), "belt id 'Board Game Night' is not a plain name"),
    "stale_policy block": (lambda f: rehash(pack(f, "solo-play", lambda p: p.update(stale_policy="block"))), "cartridges never block on age (stale_policy must be label)"),
    "missing refreshed_at": (lambda f: rehash(pack(f, "game-storage", lambda p: p.pop("refreshed_at"))), "cartridge missing refreshed_at"),
    "hidden .DS_Store": (lambda f: dict(f, **{".DS_Store": b"x"}), "names must start with a letter or digit"),
    "path climbing out": (lambda f: dict(f, **{P + "../evil.txt": b"x"}), "names must start with a letter or digit"),
    "no belt.json": (lambda f: {k: v for k, v in f.items() if not k.endswith("belt.json")}, "No belt.json found in the zip."),
}

def check(path):
    r = subprocess.run([sys.executable, "-B", os.path.join(ROOT, "tools", "check_belt.py"), path], capture_output=True, text=True)
    return r.returncode, r.stdout
bad = 0
for name, (mut, want) in CASES.items():
    p = os.path.join(TMP, name.replace(" ", "-") + ".zip")
    with zipfile.ZipFile(p, "w") as z:
        for n, b in mut(files()).items(): z.writestr(n, b)
    code, out = check(p); ok = code == 1 and want in out; bad += not ok
    print(("PASS" if ok else "FAIL"), "refused:", name, "" if ok else f"(exit {code}) {out.strip()[:300]}")
p = os.path.join(TMP, "not-a-zip.zip"); open(p, "wb").write(b"hello")
code, out = check(p); ok = code == 1 and "That file is not a zip." in out; bad += not ok; print(("PASS" if ok else "FAIL"), "refused: not a zip")
code, out = check(GOOD); ok = code == 0; bad += not ok; print(("PASS" if ok else "FAIL"), "the unbroken template passes")
print(f"{14 - bad}/14 passed"); sys.exit(1 if bad else 0)
