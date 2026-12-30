<!-- STRATA-LIVE-DEMO -->
## 🚀 Live Browser Blind-Screener (Zero-Upload Demo)

[![Open Live Screener](https://img.shields.io/badge/%F0%9F%9A%80_Live_Screener-Open_in_Browser-2563eb?style=for-the-badge)](https://huggingface.co/spaces/shjkv/statutory-risk-blind-screener)

**Try it in 5 seconds — no signup, no install, no upload.** The page runs a 635,413-key public-record index (FNV-1a Bloom filter, m=8,388,608 bits, k=7) entirely in your browser and shows a real `POSSIBLE_MATCH`.

➡️ **Primary demo for this repo: [Statutory Risk Blind-Screener](https://huggingface.co/spaces/shjkv/statutory-risk-blind-screener)**

<sub>More live demos: [ERISA 5500 Audit-Cliff](https://huggingface.co/spaces/shjkv/erisa-5500-audit-cliff-screener) &middot; [OSHA/EPA Enforcement](https://huggingface.co/spaces/shjkv/osha-epa-enforcement-screener) &middot; [UK EPR / Waste Insolvency](https://huggingface.co/spaces/shjkv/uk-epr-waste-insolvency-screener) &middot; [GLEIF LEI Parent-Liability](https://huggingface.co/spaces/shjkv/gleif-lei-parent-liability-tracer) &middot; [B2B Procurement Debarment](https://huggingface.co/spaces/shjkv/b2b-procurement-debarment-cohort-screener)</sub>

---

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kolwqaj9-cpu/strata-vintage-notary/blob/main/colab.ipynb)
[![Dataset Page](https://img.shields.io/badge/dataset-page-1f4e79)](https://kolwqaj9-cpu.github.io/strata-vintage-notary/)
[![Schema.org Dataset](https://img.shields.io/badge/schema.org-Dataset-0f7a3d)](https://raw.githubusercontent.com/kolwqaj9-cpu/strata-vintage-notary/main/dataset.jsonld)

# Strata Vintage Notary — out-of-sample timestamp commitments

<!-- WHOP_INSTANT_CARD_START -->
> **⚡ Instant Card Checkout (Stripe / Apple Pay via Whop)** — self-serve, no sales call:
> - **$29 DD-SINGLE-EVIDENCE-29 — Statutory Risk Single Evidence Record:** https://whop.com/determinationdata-com/dd-single-evidence-29-statutory-risk-single-evidence-record
> - **$149 DD-PROP-TAX-COHORT-COMPS-149 — Commercial Property Tax Cohort Comps:** https://whop.com/determinationdata-com/dd-prop-tax-cohort-comps-149-commercial-property-tax-cohort-comps
>
> Non-FCRA public-registry data product; objective factual reconciliation only, not legal, tax, or licensed appraisal advice. Determination Data is a data product of Strata Data LLC.
<!-- WHOP_INSTANT_CARD_END -->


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

<!-- STRATA_V2_GUIDE_CARD:START -->
## Strata Apex V2.0 — public data card (2026-12-17)

| Surface | Where |
|---|---|
| Bitcoin-attested vintage lock | OpenTimestamps **Bitcoin block 980,508** (vintage `2026-W51`, Merkle root `fb509aa25dfcd0d27c5e7989ab0f427cb2268661273ae275de868149c98e2df5`) — https://determinationdata.com/vintage-audit.html |
| 5-year point-in-time panel (Parquet) | `https://determinationdata.com/samples/strata_pit_panel_sample.parquet` — 14,220 parent-month rows (237 listed parents x 60 months, 2022-01..2026-12), INV_5 look-ahead violations = 0. Query over HTTPS with DuckDB: `SELECT * FROM read_parquet('https://determinationdata.com/samples/strata_pit_panel_sample.parquet') LIMIT 20;` |
| Invariants certificate INV_1..INV_5 | `PASS` — sha256 `478828dd1317ca126a0f20ccb731f94b09811e384bd674187e50357c07f4f858` |
| Machine contracts | OpenAPI 3.1.0 https://determinationdata.com/openapi.json (14 paths) · MCP manifest https://determinationdata.com/.well-known/mcp.json |
| Corporate trial (3 free unlock units, work e-mail only) | https://determinationdata.com/oem.html?ref=oem_trial#trial |
| Public stats | https://determinationdata.com/api/v1/public-stats |

Headline V2.0 counts: 233 negative 8-K events (lead-time median 162 days, hazard ratio 0.909, 95% CI 0.615-1.344);
OpenFIGI composite FIGI 236/237 and GLEIF LEI 140/237 listed parents; CapEx expansion radar 4,030 clean companies /
7,332 signals from 9 public streams; Track B registry 2,101,011 high-risk records / 1,973,970 entities (18 sources).

Zero natural-person PII. Business-to-business research only; not a consumer report; not legal, insurance or audit advice.
<!-- STRATA_V2_GUIDE_CARD:END -->

## Ecosystem entry points (0.6.2)

| Surface | Where |
| --- | --- |
| PyPI package | https://pypi.org/project/determinationdata-risk-desk/ (`determinationdata-risk-desk==0.6.2`) |
| npm package | https://www.npmjs.com/package/@determinationdata/risk-desk (`@determinationdata/risk-desk@0.6.2`) |
| GitHub Release | https://github.com/kolwqaj9-cpu/determinationdata-risk-desk/releases/tag/v0.6.2 |
| Remote MCP (primary) | https://determinationdata.com/api/mcp |
| Remote MCP (standby) | https://desk.determinationdata.com/api/mcp |
| Machine surfaces | https://determinationdata.com/openapi.json · https://determinationdata.com/.well-known/mcp.json · https://determinationdata.com/llms.txt |
| Live counters | https://determinationdata.com/api/v1/public-stats |
| Developer landing | https://determinationdata.com/developers/oem-api-mcp.html |
| Statutory data desk | https://determinationdata.com/statutory-data-desk.html |
| Vintage audit (dilisights carrier traffic) | https://determinationdata.com/vintage-audit.html |
| Distress index (state × segment slices) | https://determinationdata.com/issuer-distress-index.html |
| Self-serve trial (reference-tagged) | https://determinationdata.com/oem.html?ref=github_readme#trial |
| Registry listings | Glama · MCP registry · Smithery (see the Registry section below) |
| mcprush directory listings | https://mcprush.com/kolwqaj9-cpu/determination-data-cross-registry-risk-desk-mcp · https://mcprush.com/kolwqaj9-cpu/statutory-desk-mcp |
| Hugging Face datasets | https://huggingface.co/shjkv |
| Zenodo DOI | 10.5281/zenodo.25285373 · 10.5281/zenodo.25310704 |

Install pins in this README refer to the current release, 0.6.2. The 0.5.1 notes below are kept as
historical context for the dual-live Remote MCP failover behaviour.
