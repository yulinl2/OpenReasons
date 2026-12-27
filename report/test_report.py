"""The consolidated research report stays in sync with the live system.

These gate that `REPORT.md` is exactly what `report/build_report.build_markdown()` produces from the
live pipeline (so it can't silently rot), and that it is actually populated with the real counts,
every literature, and both numerical experiments.
"""

import functools
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))

from build_report import build_markdown


@functools.lru_cache(maxsize=1)
def _md() -> str:
    # built lazily (and once) so importing this module is cheap and a generation failure surfaces
    # as a test failure, not an import error
    return build_markdown()


def test_report_is_populated_from_the_live_pipeline():
    md = _md()
    sys.path.insert(0, str(REPO / "demo"))
    from model import build_model, DOMAINS
    m = build_model()
    c = m["counts"]
    # the headline counts appear verbatim, computed from the live model
    assert f"**{c['literatures']} literatures**" in md
    assert f"**{c['results']} results**" in md
    assert f"**{c['analogies']} cross-domain analogies**" in md
    assert f"{m['stats']['n_nodes']} nodes / {m['stats']['n_edges']} edges" in md
    # every literature is named, and both experiments are present
    for d in DOMAINS.values():
        assert d["nice"] in md
    assert "C2 — contraction modulus" in md and "C4 — fixed-point uniform convergence" in md
    assert "C5 — OGD convergence/recurrence phase diagram" in md
    assert "C7 — regret vs. last-iterate" in md
    assert "Prediction ledger — structural evidence and unresolved claims" in md
    assert "candidate evidence: `adaptive_conformal_inference` (exact confirmation unresolved)" in md
    assert "Exact structural confirmations: 0" in md
    assert "historical object identity is not established without pinned source revisions" in md
    # the C4 finite-grid estimate and known-result reproduction are labeled
    assert "κ=0.0210<1" in md and "root-n pattern" in md
    assert "Counterexample to identification by χ² alone" in md
    assert "453/500<1" in md and "3/2>1" in md
    assert "parameter-free algorithm and lower bound remain untested" in md
    assert "not independent confirmations of research discovery" in md


def test_committed_report_is_not_stale():
    committed = (REPO / "REPORT.md").read_text(encoding="utf-8")
    assert committed == _md(), "REPORT.md is stale — run `make report` to regenerate it"


def test_report_has_a_reproducibility_footer():
    md = _md()
    assert "make report" in md and "make pipeline" in md


def test_current_scope_is_not_historical_dispatch():
    md=_md()
    assert "**0 current research directions**, **4 archived directions**" in md
    assert md.count("**Historical next step (not active)**")==4
    assert md.count("**Unresolved successor (not dispatch)**")==4
    assert "old_scalar_identification_refuted" in md
