"""Auditable prediction ledger: distinguish candidate evidence from exact confirmation.

A plausible/uncertain/implausible historical judgment is not a proof. Ingested
papers linked by provenance are confirmation *candidates*. The default gate
requires equality in the currently declared target namespace and the same
complete ground relation including ordered arguments. Historical source revisions
are not pinned by this legacy schema; identity of historical mathematical objects
is therefore not established by a matching current namespace or binding. A different target or unresolved Skolem requires
an explicit, externally verified equivalence certificate; this module has no
default semantic proof verifier. Even a successful gate records represented
structural evidence, not a mathematical truth theorem.
"""
from __future__ import annotations

import json
import re
from pathlib import Path


def _candidate_papers_by_prediction(repo: Path) -> dict:
    """Keep every provenance link, rather than treating it as confirmation."""
    out = {}
    for path in sorted((repo / "grounding" / "dgroups").glob("*.json")):
        raw = json.loads(path.read_text())
        prov = raw.get("_provenance", {})
        target = raw.get("target")
        pred = prov.get("predicted_by", "") if isinstance(prov, dict) else ""
        name = target.get("name") if isinstance(target, dict) else None
        if not (isinstance(name, str) and isinstance(pred, str) and pred):
            continue
        for cid in re.findall(r"\bC\d+\b", pred):
            papers = out.setdefault(cid, [])
            if name not in papers:
                papers.append(name)
    return out


def _real_papers_by_prediction(repo: Path) -> dict:
    """Legacy unique-candidate view; ambiguous candidate links are not collapsed."""
    return {cid: papers[0] for cid, papers in _candidate_papers_by_prediction(repo).items()
            if len(papers) == 1}


_TOKEN = re.compile(r"[A-Za-z0-9_.:\-]+")


def _parse_projection(text: str):
    """Strict full parse of the existing formatter's predicate expression syntax."""
    if not isinstance(text, str):
        raise ValueError("projection must be text")
    pos = 0

    def skip():
        nonlocal pos
        while pos < len(text) and text[pos].isspace():
            pos += 1

    def expr():
        nonlocal pos
        skip()
        match = _TOKEN.match(text, pos)
        if not match:
            raise ValueError("missing expression symbol")
        name = match.group()
        pos = match.end()
        skip()
        if pos == len(text) or text[pos] != "(":
            return name
        pos += 1
        args = [expr()]
        skip()
        while pos < len(text) and text[pos] == ",":
            pos += 1
            args.append(expr())
            skip()
        if pos >= len(text) or text[pos] != ")":
            raise ValueError("missing closing parenthesis")
        pos += 1
        return (name, *args)

    result = expr()
    skip()
    if pos != len(text) or not isinstance(result, tuple):
        raise ValueError("projection must be a complete relation")
    return result


def _ground_fact(raw):
    """Read exact JSON expression; never treat identifiers as wildcards."""
    if isinstance(raw, str) and _TOKEN.fullmatch(raw):
        return raw
    if (isinstance(raw, list) and len(raw) >= 2 and isinstance(raw[0], str)
            and _TOKEN.fullmatch(raw[0])):
        return (raw[0], *(_ground_fact(x) for x in raw[1:]))
    raise ValueError("malformed fact")


def _entities(expr):
    if isinstance(expr, str):
        return {expr}
    return set().union(*(_entities(x) for x in expr[1:]))


def _confirms_structurally(repo: Path, paper_name: str, projection: str, *,
                           source_target: str | None = None,
                           equivalence_proof=None, verify_equivalence=None) -> bool:
    """Exact represented fact in the current declared namespace, or verified proof.

    This checks declared identifiers and current grounding, not the identity of
    historical objects across unpinned source revisions.

    An explicit proof is bound to the original target/projection and one concrete
    candidate target/fact. Merely declaring a mapping, citing another paper, or
    supplying an unchecked proof never passes. A caller-provided trusted verifier
    must actually validate that certificate; absent one the gate fails closed.
    No current caller supplies a semantic proof verifier.
    """
    if not isinstance(source_target, str) or not source_target or not isinstance(paper_name, str):
        return False
    try:
        expected = _parse_projection(projection)
    except (ValueError, RecursionError):
        return False

    targets = []
    for path in sorted((repo / "grounding" / "dgroups").glob("*.json")):
        raw = json.loads(path.read_text())
        tgt = raw.get("target")
        if isinstance(tgt, dict) and tgt.get("name") == paper_name:
            targets.append(tgt)
    # Two files with the same local namespace cannot establish which fact refers
    # to the original target. Do not pick one by filesystem iteration order.
    if len(targets) != 1:
        return False
    target = targets[0]
    groundings = target.get("groundings", {})
    if not isinstance(groundings, dict):
        return False
    facts = target.get("facts")
    if not isinstance(facts, list):
        return False
    for raw in facts:
        try:
            fact = _ground_fact(raw)
        except (ValueError, RecursionError):
            continue
        if not isinstance(fact, tuple):
            continue
        if (paper_name == source_target and fact == expected
                and all(not x.startswith("skolem:") and isinstance(groundings.get(x), str)
                        and groundings[x].strip() for x in _entities(fact))):
            return True
        if (isinstance(equivalence_proof, dict) and equivalence_proof.get("proof")
                and callable(verify_equivalence)
                and equivalence_proof.get("source_target") == source_target
                and equivalence_proof.get("projection") == projection
                and equivalence_proof.get("candidate_target") == paper_name
                and equivalence_proof.get("candidate_fact") == raw):
            # The verifier is trusted caller code, never a truth flag read from a
            # dgroup. Its certificate must prove these exact scoped propositions.
            try:
                if verify_equivalence(equivalence_proof) is True:
                    return True
            except Exception:
                return False
    return False


def build_ledger(repo: Path, *, equivalence_proofs=None, verify_equivalence=None) -> dict:
    evals = json.loads(
        (repo / "graph" / "evaluations" / "conjecture_evaluations.json").read_text())["evaluations"]
    directions = {d["id"]: d for d in json.loads(
        (repo / "graph" / "evaluations" / "research_directions.json").read_text())["directions"]}
    confirmations = _candidate_papers_by_prediction(repo)
    equivalence_proofs = equivalence_proofs or {}

    import importlib
    entries = []
    for e in evals:
        cid = e["id"]
        entry = {"id": cid, "verdict": e["verdict"], "statement": e["statement"],
                 "analogy": f"{e['source_base']} -> {e['source_target']}",
                 "refined_into": None, "experiment": None, "confirmed_by": None,
                 "confirmation_candidates": []}
        if e["verdict"] == "uncertain" and cid in directions:
            entry["refined_into"] = {"id": cid, "scope": directions[cid]["scope_verdict"]}
            modname = f"graphstore.experiment_{cid.lower()}"
            try:
                mod = importlib.import_module(modname)
                entry["experiment"] = modname if hasattr(mod, "run_experiment") else None
            except ModuleNotFoundError:
                entry["experiment"] = None
        verified = []
        for paper in confirmations.get(cid, []):
            ok = _confirms_structurally(repo, paper, e["projection"],
                                       source_target=e["source_target"],
                                       equivalence_proof=equivalence_proofs.get((cid, paper)),
                                       verify_equivalence=verify_equivalence)
            candidate = {"paper": paper, "structurally_verified": ok}
            entry["confirmation_candidates"].append(candidate)
            if ok:
                verified.append(candidate)
        if verified:
            entry["confirmed_by"] = verified[0]
        entries.append(entry)

    verdicts = [e["verdict"] for e in evals]
    return {
        "entries": entries,
        "summary": {
            "n_conjectures": len(evals),
            "plausible": verdicts.count("plausible"),
            "uncertain": verdicts.count("uncertain"),
            "implausible": verdicts.count("implausible"),
            "refined_into_directions": sum(1 for e in entries if e["refined_into"]),
            "backed_by_experiment": sum(1 for e in entries if e["experiment"]),
            "confirmed_by_real_paper": sum(1 for e in entries if e["confirmed_by"]),
            "with_confirmation_candidates": sum(1 for e in entries if e["confirmation_candidates"]),
        },
    }


def main(argv=None) -> int:
    here = Path(__file__).resolve().parents[2]
    repo = here.parent
    led = build_ledger(repo)
    s = led["summary"]

    print("OpenPriors — prediction ledger: candidate evidence and exact structural confirmation")
    print(f"  {s['n_conjectures']} analogical conjectures judged: "
          f"{s['plausible']} plausible, {s['uncertain']} uncertain, {s['implausible']} implausible")
    print(f"  {s['refined_into_directions']} historical uncertain -> archived directions, "
          f"all {s['backed_by_experiment']} backed by a numerical experiment")
    print(f"  {s['confirmed_by_real_paper']} exact structural confirmations; "
          f"{s['with_confirmation_candidates']} conjectures with candidate papers\n")
    for e in led["entries"]:
        tail = ""
        if e["refined_into"]:
            tail = f"  -> historical direction {e['refined_into']['id']} ({e['refined_into']['scope']}), {e['experiment']}"
        if e["confirmed_by"]:
            tail = (f"  -> CONFIRMED by real paper '{e['confirmed_by']['paper']}'"
                    f" (structurally verified: {e['confirmed_by']['structurally_verified']})")
        elif e["confirmation_candidates"]:
            tail = "  -> CANDIDATE ONLY (exact confirmation unresolved): " + ", ".join(
                x["paper"] for x in e["confirmation_candidates"])
        print(f"  {e['id']} [{e['verdict']:>11}] {e['statement'][:64]}{tail}")

    # invariants (CI gate; explicit raise so it holds under `python -O`)
    entries = {e["id"]: e for e in led["entries"]}
    checks = [
        (s["implausible"] >= 1,
         "the judge must discriminate — at least one conjecture rejected as implausible"),
        (all(e["refined_into"] for e in led["entries"] if e["verdict"] == "uncertain"),
         "every historical uncertain conjecture must retain its archived direction"),
        (all(e["experiment"] for e in led["entries"] if e["verdict"] == "uncertain"),
         "every historical direction must retain its runnable numerical control (not dispatch)"),
        (all(e["confirmed_by"] is None or e["confirmed_by"]["structurally_verified"] is True
             for e in led["entries"]), "no unchecked paper may be promoted"),
        (entries["C6"]["verdict"] == "plausible" and
         any(c["paper"] == "adaptive_conformal_inference"
             for c in entries["C6"]["confirmation_candidates"]),
         "retain C6's historical verdict and candidate paper"),
    ]
    for ok, msg in checks:
        if not ok:
            raise SystemExit(f"prediction-ledger invariant violated: {msg}")
    print("\n  Structural evidence and historical judgments remain distinct; "
          "mathematical truth is not certified by this ledger.")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
