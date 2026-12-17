#!/usr/bin/env python3
"""verify_merkle_proof.py — zero-dependency verifier for the Strata Vintage Notary.

Usage:
  python verify_merkle_proof.py --vintage 2026-W51            # recompute root from leaf digests
  python verify_merkle_proof.py --vintage 2026-W51 --leaf "2026-W51|EMB_R4001|<sha256>|T3_LEGACY_36M_PLUS"
  python verify_merkle_proof.py --vintage 2026-W51 --ots      # also parse the .ots timestamp proof

Conventions
  * leaf_str  = "<vintage_id>|<family_id>|<blind_uid_sha256>|<severity_tier>"
  * leaf_hash = SHA-256(leaf_str.encode("utf-8"))
  * parent    = SHA-256(left_bytes || right_bytes);  an odd layer duplicates its last node
  * root      = 32-byte Merkle root; hex = merkle_root_sha256
"""
import argparse, hashlib, json, os, sys

def leaf_hash(leaf_str: str) -> bytes:
    return hashlib.sha256(leaf_str.encode("utf-8")).digest()

def merkle_root(hex_leaves):
    layer = [bytes.fromhex(h) for h in hex_leaves]
    if not layer:
        return hashlib.sha256(b"").digest()
    while len(layer) > 1:
        nxt = []
        for i in range(0, len(layer), 2):
            l = layer[i]
            r = layer[i + 1] if i + 1 < len(layer) else layer[i]
            nxt.append(hashlib.sha256(l + r).digest())
        layer = nxt
    return layer[0]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vintage", required=True)
    ap.add_argument("--leaf", default=None)
    ap.add_argument("--ots", action="store_true")
    a = ap.parse_args()
    base = os.path.dirname(os.path.abspath(__file__))
    vdir = os.path.join(base, "vintages", a.vintage)
    man = json.load(open(os.path.join(vdir, "vintage_manifest.json"), encoding="utf-8"))
    leaves = json.load(open(os.path.join(vdir, "leaf_digests.json"), encoding="utf-8"))["leaf_hashes"]
    root = merkle_root(leaves).hex()
    ok = (root == man["merkle_root_sha256"]) and (len(leaves) == man["n_leaves"])
    print(json.dumps({"vintage": a.vintage, "n_leaves": len(leaves), "recomputed_root": root,
                      "manifest_root": man["merkle_root_sha256"], "root_ok": ok}))
    if a.leaf is not None:
        lh = leaf_hash(a.leaf).hex()
        print(json.dumps({"leaf": a.leaf[:48] + "...", "leaf_hash": lh, "included": lh in set(leaves)}))
    if a.ots:
        p = os.path.join(vdir, "merkle_root.ots")
        raw = open(p, "rb").read()
        header_ok = raw[:2] == b"\x01\x08" or raw[:2] == b"\x00\x00"
        magic = b"OpenTimestamps" in raw[:16] or raw[:2] in (b"\x00\x00", b"\x01\x08")
        print(json.dumps({"ots_path": "vintages/%s/merkle_root.ots" % a.vintage, "ots_bytes": len(raw),
                          "ots_kind": "detached_timestamp_file" if raw[:2] == b"\x00\x00" or b"OpenTimestamps" in raw[:16] else "raw_timestamp",
                          "ots_magic_ok": bool(magic),
                          "root_digest_present": bytes.fromhex(man["merkle_root_sha256"]) in raw}))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
