"""Generate `REPORT.md` — the consolidated, auditable research report, live from the pipeline.

Where the interactive demo (`demo/`) is the *visual* front door, this is the *prose* one: a single
Markdown document a technical reader can audit top-to-bottom, with **every number computed from the
same code paths the pipeline uses** (via `demo.model.build_model`) plus the four historical numerical controls (C2, C4, C5, C7). So the report can never drift from what OpenReasons computes — a
CI gate rebuilds it and fails on any diff (`report/test_report.py` + `report-ci`).

    decomposer/.venv/bin/python report/build_report.py         # writes REPORT.md
"""

from __future__ import annotations

from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent


def _sys_path() -> None:
    import sys
    for p in ("demo", "graph/src", "retrieval/src", "analogy/src", "grounding/src"):
        sp = str(REPO / p)
        if sp not in sys.path:
            sys.path.insert(0, sp)


def _fmt(x: float, n: int = 3) -> str:
    return f"{x:.{n}f}"


def build_markdown() -> str:
    _sys_path()
    from model import build_model, DOMAINS
    from graphstore.experiment_c2 import same_mismatch_counterexample
    from graphstore.experiment_c4 import run_experiment as run_c4
    from graphstore.experiment_c5 import run_experiment as run_c5
    from graphstore.experiment_c7 import run_experiment as run_c7
    from graphstore.prediction_ledger import build_ledger

    m = build_model()
    c = m["counts"]
    lines: list = []
    w = lines.append

    w("# OpenReasons — historical pipeline evidence report")
    w("")
    w("> **Auto-generated** from the live pipeline by `report/build_report.py`. Every figure below is "
      "computed from the same code paths `make pipeline` runs — do not edit by hand; run "
      "`make report` to regenerate. A CI gate fails if this file is stale.")
    w("")
    w("OpenReasons is primarily a claim/document decomposition and source-linked formal encoding "
      "instrument (owner scope, 2026-10-16); the separate OpenPriors programme studies novelty, "
      "provenance and reconstructability. This report preserves the historical structural-matching "
      "pipeline, candidate judgments and numerical controls. CI verifies declared implementation "
      "invariants, not scientific novelty, mathematical truth or semantic completeness.")
    w("")
    w(f"At a glance: **{c['literatures']} literatures**, **{c['results']} results**, "
      f"**{c['analogies']} cross-domain analogies**, **{c['conjectures']} judged conjectures**, "
      f"**{c['directions']} current research directions**, **{c['historical_directions']} archived directions**, over a unified graph of "
      f"**{m['stats']['n_nodes']} nodes / {m['stats']['n_edges']} edges**.")
    w("")

    # 1. the literatures
    w("## 1. Encoded literatures")
    w("")
    w("| Field | Results | Mean structural residual | Largest structural residual (score) |")
    w("|---|---|---|---|")
    for key, d in DOMAINS.items():
        rs = [r for r in m["results"] if r["domain"] == key]
        if not rs:
            continue
        mean_nov = sum(r["novelty"] for r in rs) / len(rs)
        top = max(rs, key=lambda r: r["novelty"])
        w(f"| {d['nice']} | {len(rs)} | {_fmt(mean_nov)} | `{top['name']}` ({_fmt(top['novelty'])}) |")
    w("")
    w("*Historical score named novelty = 1 − best-prior structural coverage, not a validated scientific novelty measure (a prior must be no larger than the result it "
      "covers, so a descendant can't 'explain away' its ancestor).*")
    w("")

    # 2. lineage
    w("## 2. Reasoning lineage")
    w("")
    w("Candidate links between encoded results, computed from grounded structure alone (no citation "
      "metadata) — objects are results, the relation is *extends*, attributes are the structural residual; historical descent is not established:")
    w("")
    for key, d in DOMAINS.items():
        childs = [r for r in m["results"] if r["domain"] == key and r["parent"]]
        if not childs:
            continue
        for r in sorted(childs, key=lambda r: r["novelty"]):
            w(f"- **{d['nice']}**: `{r['parent']}` → `{r['name']}` "
              f"(novelty {_fmt(r['novelty'])})")
    w("")

    # 3. cross-domain analogies
    w("## 3. Cross-domain analogies")
    w("")
    w("Discovered by the structure-mapping engine with **roles read from CAUSE structure, "
      "unsupervised** within the supplied encodings — the chosen CAUSE labels are prior structure. Each edge aligns a structural-property/"
      "guarantee pair across two literatures:")
    w("")
    w("| A | B | SME score | correspondences |")
    w("|---|---|---|---|")
    for e in sorted(m["analogies"], key=lambda e: -e["score"])[:12]:
        # the mapping is built from a set upstream, so iteration order isn't stable — sort
        # before slicing so the preview (and thus REPORT.md) is reproducible across runs
        items = sorted((e["corr"] or {}).items())
        corr = "; ".join(f"{a}↔{b}" for a, b in items[:3])
        if len(items) > 3:                              # no silent caps: flag the overflow
            corr += f" (+{len(items) - 3} more)"
        w(f"| `{e['a']}` | `{e['b']}` | {_fmt(e['score'], 1)} | {corr or '—'} |")
    shown = min(12, len(m["analogies"]))
    if len(m["analogies"]) > shown:
        w(f"")
        w(f"*(showing the {shown} highest-scoring of {len(m['analogies'])} analogies.)*")
    w("")

    # 4. discovered roles
    w("## 4. Discovered structural roles")
    w("")
    w("The role each functor plays is *discovered* from its position in the `CAUSE` glue "
      "(premise vs. conclusion, arity), not declared. The shared **`PC::2`** (structural-property) "
      "role is what makes the four fields analogous:")
    w("")
    w("| Functor | Role |")
    w("|---|---|")
    for functor, role in sorted(m["roles"].items()):
        w(f"| `{functor}` | `{role}` |")
    w("")

    # 5. conjectures + verdicts
    w("## 5. Conjectures and verdicts")
    w("")
    w("Candidate inferences projected across an analogy (Epic P), then judged by an in-session "
      "sub-agent behind a deterministic grounding gate (Epic Q):")
    w("")
    for cj in m["conjectures"]:
        w(f"- **{cj['id']}** — _{cj['verdict']}_: {cj['statement']}")
        w(f"  - reasoning: {cj['reasoning']}")
    w("")

    # 6. current and historical research directions
    w("## 6. Research directions: current scope and history")
    w("")
    w("No reviewed active research launch follows from the historical discovery verdicts. "
      "Original proposals and numerical controls remain archived; successor questions are unresolved candidates only.")
    w("")
    for d in m["historical_directions"]:
        h=d["historical"]
        w(f"### {h['id']} — archived ({d['state']})")
        w(f"- **Current scope**: {d['reason']}")
        w(f"- **Unresolved successor (not dispatch)**: {d['successor_question']}")
        w(f"- **Historical precise statement**: {h['precise_statement']}")
        w(f"- **Historical open question**: {h['open_question']}")
        w(f"- **Historical next step (not active)**: {h['next_step']}")
        w("")

    # 7. experiments
    w("## 7. Numerical experiments")
    w("")
    w("Historical numerical controls, not independent confirmations of research discovery, in pure Python "
      "(project doctrine):")
    w("")
    w("### C2 — contraction modulus vs. change-of-measure (finite MDP)")
    w("")
    ex = m["experiment"]
    w(f"Representative trial 0 of five seeded random {ex['n_states']}-state Markov chains (γ={ex['gamma']}), the L2(μ) contraction "
      f"modulus of the discounted Markov operator γP, as the weighting μ moves away from the "
      f"stationary d:")
    w("")
    w("| χ²(d‖μ) | L2(μ) modulus |")
    w("|---|---|")
    for p in ex["points"]:
        w(f"| {_fmt(p['chi2'], 4)} | {_fmt(p['modulus'], 4)} |")
    w("")
    w(f"At μ=d the modulus is exactly γ={ex['gamma']} (weighted stationary L2 norm). "
      "The reported monotonic increase is for the restricted interpolation, not a general identification result.")
    w("")
    witness = same_mismatch_counterexample()
    w("**Counterexample to identification by χ² alone.** Let d=(1/2,1/2), μ=(9/10,1/10), "
      "γ=9/10, χ²(d‖μ)=16/9, and J have every entry 1/2. Both "
      "Pε=(1−ε)I+εJ (ε=1/100 and ε=1) are positive symmetric stochastic matrices with "
      "the same stationary d. Since ‖J‖_L2(μ)=√(1+χ²)=5/3, the triangle inequality gives "
      "γ‖P₀.₀₁‖≤(9/10)(99/100+5/300)=453/500<1; at ε=1 the modulus is exactly 3/2>1. "
      f"The numerical cross-check gives {witness['moduli'][0]:.6f} and {witness['moduli'][1]:.6f}. "
      "The mismatch cannot determine the modulus or even contraction status without operator information. "
      "This does not refute valid mismatch-dependent bounds under additional premises. "
      "For a sharper characterization, test candidate functionals jointly with operator geometry.")
    w("")
    w("### C4 — fixed-point uniform convergence (Gaussian-mixture EM)")
    w("")
    c4 = run_c4(seed=0)
    w(f"On the Balakrishnan–Wainwright–Yu symmetric 2-Gaussian-mixture EM operator "
      f"M(θ)=E[X·tanh(Xθ/σ²)] (θ*={c4['theta_star']}, σ={c4['sigma']}): population fixed point "
      f"M(θ*)=θ* recovered as {_fmt(c4['pop_fixed_point'], 6)}, local derivative-grid maximum "
      f"κ={_fmt(c4['kappa'], 4)}<1. Known Banach perturbation bound, illustrated using finite-grid estimates (30 simulations per n):")
    w("")
    w("| n | εₙ (41-point grid max) | fixed-point error | bound εₙ/(1−κ) | εₙ·√n |")
    w("|---|---|---|---|---|")
    for lv in c4["levels"]:
        w(f"| {lv['n']} | {_fmt(lv['eps'], 4)} | {_fmt(lv['fp_err'], 4)} | "
          f"{_fmt(lv['bound'], 4)} | {_fmt(lv['eps_sqrt_n'])} |")
    w("")
    w("The errors in this one symmetric mixture track the known bound; the root-n pattern "
      "is a numerical reproduction at five sample sizes, not a proof of uniform convergence "
      "or a new generator. The population expectation uses a finite quadrature.")
    w("")
    w("### C5 — OGD convergence/recurrence phase diagram vs. the spectral radius")
    w("")
    c5 = run_c5(seed=0)
    w(f"Direction C5 — generated, judged *uncertain*, and refined in the same loop — proposed "
      f"testing whether vanilla OGD's last-iterate behaviour on two-player quadratic games "
      f"F(z)=(μI+γS)z+b is governed by the spectral radius ρ of the linearized map "
      f"(η={c5['eta']}, {c5['steps']} steps):")
    w("")
    w("| μ | γ | ρ (spectral) | empirical rate | phase |")
    w("|---|---|---|---|---|")
    for cell in c5["cells"]:
        w(f"| {_fmt(cell['mu'], 2)} | {_fmt(cell['gamma'], 2)} | {_fmt(cell['rho'], 4)} | "
          f"{_fmt(cell['empirical_rate'], 4)} | {cell['phase']} |")
    w("")
    d5 = c5["dichotomy"]
    w(f"The empirical per-step rate equals ρ in every cell (the OGD map is a scaled rotation); "
      f"the Banach condition η<2μ/L² is exactly ρ<1; and at the bilinear pole the averaged play "
      f"converges toward the equilibrium (dist {_fmt(d5[-1]['avg_dist'], 2)}) while the last "
      f"iterate wanders away (dist {_fmt(d5[-1]['last_dist'], 2)}) — no attracting fixed point, "
      f"a finite illustration of C5. For a scaled rotation M, the one-step norm equals ρ by construction; these cells check the recurrence, not discovery.")
    w("")
    w("### C7 — regret vs. last-iterate: the price of adversarial robustness")
    w("")
    c7 = run_c7()
    w(f"Direction C7 proposed quadratics f_t(x)=½(x−c_t)ᵀdiag(1,κ)(x−c_t) across three regimes "
      f"(offline / adversarial / drifting, horizon T={c7['horizon']}), comparing the informed "
      f"constant step η=1/L against the regret-optimal schedule η_t=min(1/L, 1/(μt)):")
    w("")
    w("| κ | geometric rate (=1−1/κ) | robust-schedule exponent | informed err@T | "
      "robust err@T | tracking err / δ(κ−1) |")
    w("|---|---|---|---|---|---|")
    for r in c7["regimes"]:
        k = r["kappa"]
        track_s = _fmt(r["tracking"][0.001] / (0.001 * (k - 1))) if k > 1 else "— (exact)"
        w(f"| {k:.0f} | {_fmt(r['geometric_rate'], 4)} | {_fmt(r['poly_exponent'], 2)} | "
          f"{r['informed_final_err']:.1e} | {r['robust_err_marks'][c7['horizon']]:.1e} | "
          f"{track_s} |")
    w("")
    w("The same curvature modulus drives both theorems through a lossy bridge: the informed step "
      "contracts geometrically at exactly 1−1/κ while the regret-optimal schedule (stable "
      "regret/log T) decays only polynomially (exponent −1) — a **price of robustness** that "
      "grows with conditioning in this particular schedule and vanishes at κ=1; under drift the informed iterate tracks at "
      "exactly δ(κ−1). Both schedules know the curvature; the proposed parameter-free algorithm and lower bound remain untested.")
    w("")

    # 8. the prediction ledger — candidate evidence versus exact confirmation
    led = build_ledger(REPO)
    ls = led["summary"]
    w("## 8. Prediction ledger — structural evidence and unresolved claims")
    w("")
    w(f"Of **{ls['n_conjectures']}** analogical conjectures it projected and judged "
      f"({ls['plausible']} plausible, {ls['uncertain']} uncertain, {ls['implausible']} "
      f"implausible), every historical uncertain one was refined into an archived direction and carried to a "
      f"numerical control. These controls do not settle the open research directions. Exact structural confirmations: {ls['confirmed_by_real_paper']}; "
      f"conjectures with candidate papers: {ls['with_confirmation_candidates']}. Historical verdicts are not proof. The exact gate compares current declared namespaces and ordered grounded arguments; historical object identity is not established without pinned source revisions:")
    w("")
    w("| conjecture | verdict | fate |")
    w("|---|---|---|")
    for e in led["entries"]:
        if e["confirmed_by"]:
            fate = (f"**confirmed** by real paper `{e['confirmed_by']['paper']}` "
                    f"(structurally verified)")
        elif e["confirmation_candidates"]:
            papers = ", ".join(f"`{c['paper']}`" for c in e["confirmation_candidates"])
            fate = f"candidate evidence: {papers} (exact confirmation unresolved)"
        elif e["refined_into"]:
            fate = (f"→ historical direction {e['refined_into']['id']} "
                    f"({e['refined_into']['scope']}), `{e['experiment'].split('.')[-1]}`")
        elif e["verdict"] == "plausible":
            fate = "open plausible prediction"
        else:
            fate = "historically judged implausible"
        w(f"| {e['id']} — {e['statement'][:56].rstrip()}… | {e['verdict']} | {fate} |")
    w("")
    w("C6 remains a historical plausible judgment. The linked Gibbs–Candès ACI paper "
      "supports a related online-conformal mechanism, but it changes the original target "
      "and argument bindings. Candidate evidence is retained; no exact mathematical "
      "confirmation follows from the shared relation labels.")
    w("")
    w("For C6, \"0 exact confirmations\" holds by construction, not as an empirical finding: "
      "its projection contains a skolem (`skolem:the_losses`), which the exact gate never accepts, "
      "and the candidate paper has a different name from the original target, which needs an "
      "equivalence verifier that no caller supplies.")
    w("")

    # footer
    w("## Reproducibility")
    w("")
    w("```")
    w("make setup        # pinned deps, pure-Python")
    w("make pipeline     # the unified graph + discover/predict/evaluate")
    w("make experiment   # reviewed current scope (no launch)")
    w("make historical-controls  # explicit archived numerical controls")
    w("make report       # regenerate this file")
    w("make test         # every epic's unit tests + integration")
    w("```")
    w("")
    return "\n".join(lines) + "\n"


def build() -> Path:
    md = build_markdown()
    out = REPO / "REPORT.md"
    out.write_text(md, encoding="utf-8")
    print(f"wrote {out} ({len(md):,} bytes, {md.count(chr(10))} lines)")
    return out


if __name__ == "__main__":
    build()
