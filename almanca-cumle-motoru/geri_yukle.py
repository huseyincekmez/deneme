#!/usr/bin/env python3
"""Usage: python geri_yukle.py /path/to/parts/MANIFEST.json /output/path
Get all parts and MANIFEST.json from private authorized Drive folder.
No network access or credentials required by this script."""
import hashlib, json, pathlib, sys, zipfile
manifest=pathlib.Path(sys.argv[1])
m=json.loads(manifest.read_text(encoding="utf-8"))
out=pathlib.Path(sys.argv[2])
assert not out.exists(), "Never overwrite an existing candidate"
tmp=out.with_name(out.name+".incomplete")
assert not tmp.exists()
h=hashlib.sha256()
try:
    with tmp.open("xb") as f:
        for p in m["parts"]:
            b=(manifest.parent/p["name"]).read_bytes()
            assert len(b)==p["bytes"] and hashlib.sha256(b).hexdigest()==p["sha256"],p["name"]
            f.write(b);h.update(b)
    assert tmp.stat().st_size==m["bytes"] and h.hexdigest()==m["sha256"],"Whole-file mismatch"
    if m["file"].endswith(".zip"):
        with zipfile.ZipFile(tmp) as z:
            assert len(z.infolist())==m["entries"] and z.testzip() is None
    tmp.rename(out)
    print("PASS",out,h.hexdigest())
except BaseException:
    if tmp.exists():tmp.unlink()
    raise
