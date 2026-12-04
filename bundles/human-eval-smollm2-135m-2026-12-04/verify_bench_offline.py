#!/usr/bin/env python3
"""Standalone verifier for a model-bench bundle (imports no CAIN code)."""
import hashlib, json, sys
from pathlib import Path
C=[]
def ok(n,c,d=""): C.append(("PASS " if c else "FAIL ")+n+(f" ({d})" if d else "")); return bool(c)
def sha(b): return hashlib.sha256(b).hexdigest()
def merkle(f):
    l=[hashlib.sha256(b"\x00"+f"{k}:{v}".encode()).digest() for k,v in sorted(f.items())]
    while len(l)>1: l=[hashlib.sha256(b"\x01"+l[i]+l[i+1]).digest() if i+1<len(l) else l[i] for i in range(0,len(l),2)]
    return l[0].hex()
def main(b):
    b=Path(b); man=json.loads((b/"MANIFEST.json").read_text())
    for rel,h in man["files"].items(): ok("hash:"+rel,(b/rel).exists() and sha((b/rel).read_bytes())==h)
    ok("merkle",merkle(man["files"])==(b/"MERKLE_ROOT.txt").read_text().strip())
    sig=json.loads((b/"SIGNATURE.json").read_text())
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        pk=Ed25519PublicKey.from_public_bytes(bytes.fromhex(sig["public_key"]))
        pk.verify(bytes.fromhex(sig["signature"]),f"{sig['bundle_name']}:{sig['merkle_root']}:{sig['manifest_sha256']}".encode())
        ok("ed25519_signature",True)
    except Exception as e: ok("ed25519_signature",False,str(e)[:80])
    rows=[json.loads(l) for l in (b/"rows.jsonl").read_text().splitlines() if l.strip()]
    rep=json.loads((b/"REPORT.json").read_text())
    ok("rows",len(rows)==rep["rows"])
    ok("raw_pass",sum(1 for r in rows if r["raw_ok"])==rep["raw_pass"])
    ok("fixed",sum(1 for r in rows if r["fixed"])==rep["fixed"])
    if not rep.get("local"):
        ok("api_errors",sum(1 for r in rows if r.get("raw_error") and not r["raw_ok"] and r.get("raw_usage")=={} )==rep["api_errors"])
    ok("status_line",rep["status_line"].startswith("AGI: NOT ESTABLISHED"))
    ok("decision_consistent",(rep["decision"]!="CONFIRMED") or rep["governed_delta"]>0)
    print("\n".join(C)); p=sum(1 for x in C if x.startswith("PASS ")); print(f"\nSUMMARY: {p}/{len(C)} checks passed")
    return 0 if p==len(C) else 1
if __name__=="__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv)>1 else "."))
