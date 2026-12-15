# HU-SOVEREIGN-TRUST-MESH v1.0

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-0_%28100%25_Python_Stdlib%29-success.svg)](pyproject.toml)
[![IEEE-754 Floats](https://img.shields.io/badge/IEEE--754_Floats-0_%28Exact_Fraction_Q%29-gold.svg)](hu_sovereign_trust_mesh/jcs_p256_ed25519_merkle_kernel.py)
[![Adversarial Mutants](https://img.shields.io/badge/Adversarial_Mutants_Killed-67%2F67-brightgreen.svg)](tests/test_constellation.py)

**`hu-sovereign-trust-mesh`** is a **100% pure-stdlib, zero-dependency Python 3.11–3.13 cryptographic & regulatory reference mesh** for **Linux Foundation / Agentic AI Foundation (AAIF)** ecosystems (**Model Context Protocol `2026-07-28`** and **Agent2Agent `lf.a2a.v1` v1.0**), forged and verified across **8 Cathedrals (`M1..M8`, `2,944` Titans = `8 × 368`)** with **zero external PyPI packages**, **zero outbound network/filesystem I/O**, **zero IEEE-754 floats** (`fractions.Fraction` over $\mathbb{Q}$), and **`67/67` adversarial mutants killed under `python3 -I`**.

> **Honest Scope (`WO-13` Self-Assessment Disclosure):** Algorithmic, cryptographic, privacy, and software-supply-chain reference library and deterministic self-test suite. Not a Notified Body conformity certificate under Regulation (EU) 2024/2847 (CRA) or Regulation (EU) 2024/1689 (EU AI Act), and not a hardware safety controller.

---

## 8-Cathedral Topological DAG (`M1..M8`)

| ID | Module | Standards & Deterministic Capabilities | AST Nodes | Mutants Killed |
|---|---|---|---:|---:|
| **`M1`** | `jcs_p256_ed25519_merkle_kernel.py` | **RFC 8785 JCS** (strict I-JSON, `-0` & float rejection, UTF-16 key ordering), Exact $\mathbb{Q}$, pure-Python **NIST P-256 `ES256` low-S**, **RFC 8032 `Ed25519`** (`L` bound check), **RFC 6962 `SHA-384`** Merkle trees (`0x00`/`0x01` domain separation & odd-leaf resistance) | `8,066` | `8 / 8` |
| **`M2`** | `mcp_a2a_dpop_rfc8707_guard.py` | **MCP `2026-07-28` & A2A v1.0 OAuth 2.1 Guard**: **RFC 9449 DPoP** (`dpop+jwt`, `htm`, `htu`, `ath`, `cnf.jkt` **RFC 7638** thumbprint, bounded `jti` anti-replay) + **RFC 8707 Resource Indicators** anti-confused-deputy binding | `7,912` | `8 / 8` |
| **`M3`** | `plants_mtc09_c2sp_tlog_verifier.py` | **IETF PLANTS `draft-ietf-plants-mtc-09`** Merkle Tree Certificates (`SHA-384` subtree inclusion & consistency proofs) + **C2SP `tlog-tiles` / `tlog-checkpoint`** cosignature verifier (classical + post-quantum hybrid witness threshold policy) | `7,924` | `8 / 8` |
| **`M4`** | `eu_cra_cyclonedx_csaf_enisa_engine.py` | **EU Cyber Resilience Act (Regulation (EU) 2024/2847)** Art. 14 deterministic SLA clock (`24h` early warning, `72h` notification, `14d` final report — **obligatory from Sept 11, 2026**), **CycloneDX 1.6**, **OASIS CSAF 2.0** & **OpenVEX** generator/verifier | `7,950` | `9 / 9` |
| **`M5`** | `rule14_epistemic_receipt_sanctuary.py` | **Rule 14 Zero-PII Sanctuary** (salted irreversible redaction of emails, phones, IBANs, JWTs, API keys), **Ed25519-signed tool execution receipts**, and deterministic **Epistemic Anti-Hallucination Claim Firewall** (`CostZeroStopError` on unbacked claims) | `8,189` | `8 / 8` |
| **`M6`** | `x402_erc8004_escrow_arbiter.py` | **Conditional `x402` Proof-of-Delivery Escrow State Machine** (`HELD` $\to$ `SETTLED` / `REFUNDED_COST_ZERO_STOP`), Exact-$\mathbb{Q}$ `50 % / 25 % / 25 %` conservation split, DPoP sender-binding, and **ERC-8004 Validation Registry** signed Merkle record | `8,085` | `8 / 8` |
| **`M7`** | `zero_trust_aaif_mesh_gateway.py` | **Unified AAIF Zero-Trust Mesh Gateway** composing `M1..M6` into a single fail-closed pipeline for **MCP `tools/call`** and **A2A `SendMessage`** with atomic rollback on any failure | `7,680` | `10 / 10` |
| **`M8`** | `sovereign_mesh_crown_integrator.py` | **Sovereign Mesh Crown Integrator** sealing all 8 Cathedrals into a single **RFC 6962 `SHA-384`** Crown Bundle with cross-cathedral verification and **`67 / 67`** aggregated adversarial mutant ledger | `5,005` | `8 / 8` (`67` total) |

---

## Quick Verification (`python3 -I`, Zero Install Required)

```bash
python3 -I tests/test_constellation.py
```

Or invoke the Crown Integrator directly:

```python
from hu_sovereign_trust_mesh import sovereign_mesh_crown_integrator as crown

report = crown.run_self_tests()
assert report["all_passed"] is True
assert report["constellation_total_mutants_killed"] == 67
print("Crown Merkle Root (SHA-384):", report["crown_merkle_root_sha384"])
```

---

## License & Security

- **License:** Apache License 2.0 (`LICENSE`, `SPDX-License-Identifier: Apache-2.0`)
- **Security Policy & Coordinated Vulnerability Disclosure:** see [`SECURITY.md`](SECURITY.md) and `https://homouniversalis.ai/.well-known/security.txt` (RFC 9116).
