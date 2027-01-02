#!/usr/bin/env python3
"""Build the software.zqmlabs.com static site into dist/ (stdlib only, no dependencies).

The site source is site/ (a single self-contained index.html). The build is a
byte-exact copy plus validation, so a rebuild of a known commit reproduces
that commit's deployable bundle exactly. It prints a sha256 manifest of the
output; compare it against the live site to prove what is deployed.

Usage: python3 build.py [--out dist]
"""
import argparse, hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent
SOURCE = ROOT / "site"

def build(out: pathlib.Path) -> dict:
    if not (SOURCE / "index.html").is_file():
        raise SystemExit(f"missing {SOURCE / 'index.html'}")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    manifest = {}
    for src in sorted(p for p in SOURCE.rglob("*") if p.is_file()):
        rel = src.relative_to(SOURCE)
        dst = out / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        data = src.read_bytes()
        dst.write_bytes(data)
        manifest[rel.as_posix()] = (len(data), hashlib.sha256(data).hexdigest())
    index = (out / "index.html").read_bytes()
    if not index.lstrip().lower().startswith(b"<!doctype html"):
        raise SystemExit("dist/index.html does not start with <!DOCTYPE html")
    if b"<title>" not in index.lower():
        raise SystemExit("dist/index.html has no <title>")
    return manifest

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default="dist", help="output directory (default: dist)")
    args = ap.parse_args()
    manifest = build(pathlib.Path(args.out))
    for rel, (size, digest) in sorted(manifest.items()):
        print(f"{digest}  {size:>8}  {rel}")
    print(f"built {len(manifest)} file(s) into {args.out}/")
    return 0

if __name__ == "__main__":
    sys.exit(main())
