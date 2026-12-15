# SPDX-FileCopyrightText: 2026 David Porto Baraldés (Homo Universalis / Viveka)
# SPDX-License-Identifier: Apache-2.0
"""Hermetic `python3 -I` verification suite for `hu-sovereign-trust-mesh` (`67/67` mutants killed)."""

from __future__ import annotations

import ast
import importlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

MODULES = (
    ("jcs_p256_ed25519_merkle_kernel", 8),
    ("mcp_a2a_dpop_rfc8707_guard", 8),
    ("plants_mtc09_c2sp_tlog_verifier", 8),
    ("eu_cra_cyclonedx_csaf_enisa_engine", 9),
    ("rule14_epistemic_receipt_sanctuary", 8),
    ("x402_erc8004_escrow_arbiter", 8),
    ("zero_trust_aaif_mesh_gateway", 10),
    ("sovereign_mesh_crown_integrator", 8),
)


def main() -> None:
    preloaded_modules = set(sys.modules)
    total_killed = 0
    for mod_name, min_mutants in MODULES:
        fpath = ROOT / "hu_sovereign_trust_mesh" / f"{mod_name}.py"
        src = fpath.read_text(encoding="utf-8")
        tree = ast.parse(src, filename=str(fpath))
        n_ast = sum(1 for _ in ast.walk(tree))
        assert n_ast <= 8200, f"{mod_name} AST nodes {n_ast} > 8200"
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise AssertionError(f"IEEE-754 float literal found in {mod_name}")
        mod = importlib.import_module(f"hu_sovereign_trust_mesh.{mod_name}")
        res = mod.run_self_tests()
        assert res.get("all_passed") is True, f"{mod_name} failed: {res}"
        killed = int(res.get("mutants_killed", 0))
        assert killed >= min_mutants, f"{mod_name} killed {killed} < {min_mutants}"
        total_killed += killed
        print(f"[PASS] {mod_name}: AST={n_ast} <= 8200, mutants_killed={killed}")

    newly_imported = set(sys.modules) - preloaded_modules
    for forbidden in ("socket", "urllib", "http", "ssl", "subprocess"):
        assert not any(m == forbidden or m.startswith(f"{forbidden}.") for m in newly_imported), (
            f"Forbidden module {forbidden} imported by hu_sovereign_trust_mesh"
        )

    assert total_killed == 67, f"Expected 67 total mutants killed, got {total_killed}"
    print(f"\nALL 8 CATHEDRALS VERIFIED CLEAN: {total_killed}/67 adversarial mutants killed, 0 floats, 0 dependencies.")


if __name__ == "__main__":
    main()
