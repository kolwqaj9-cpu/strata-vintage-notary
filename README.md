# Strata Vintage Notary — out-of-sample timestamp commitments

This repository is a public, append-only audit trail that proves **when** each
out-of-sample ("vintage") blind-match book was locked. It contains no company names,
no personal data, no EINs and no client identifiers — only salted SHA-256 blind tokens
organised into a Merkle tree, plus OpenTimestamps proofs anchored to the Bitcoin calendars.

## Layout

```
vintages/<YYYY-Www>/vintage_manifest.json   # leaf count, families, merkle_root_sha256, lock_date
vintages/<YYYY-Www>/leaf_digests.json       # sorted leaf hashes (SHA-256 of each canonical leaf string)
vintages/<YYYY-Www>/merkle_root.ots         # OpenTimestamps detached proof for the 32-byte root (calendar a)
vintages/<YYYY-Www>/merkle_root.b.ots       # OpenTimestamps detached proof from calendar b
verify_merkle_proof.py                      # zero-dependency Python 3 verifier
```

## Leaf format

```
leaf_str  = "<vintage_id>|<family_id>|<blind_uid_sha256>|<severity_tier>"
leaf_hash = SHA-256(leaf_str)
```

`blind_uid_sha256` is always a 64-hex SHA-256 token. K04 packets already carry 64-hex blind tokens;
legacy K05 packets carry 32-hex tokens which are domain-separated and re-hashed as
`SHA-256("STRATA_APEX_K05_NORM_V1|" + family_id + "|" + legacy_token)`.

## Verify

```bash
python verify_merkle_proof.py --vintage 2026-W51 --ots
```

The script recomputes the 32-byte Merkle root from `leaf_digests.json`, compares it with the
manifest and checks that the OTS proof embeds the same root digest. To anchor independently,
download the `.ots` file and check it against any OpenTimestamps client
(`ots info vintages/2026-W51/merkle_root.ots`); the calendar attestation is upgraded to a
Bitcoin block attestation once the transaction confirms.

## What is committed vs. what is not

* Committed: blind tokens (salted SHA-256), family ids, severity tier labels, tree root, timestamps.
* Never committed: legal names, EINs, addresses, contacts, client queries, any production path.
