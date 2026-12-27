"""Discovery loop (Epic Y): turn the OPEN conjectures into precise research directions.

Epic Q judged each analogical conjecture plausible / uncertain / implausible. The *uncertain*
ones are the interesting residue — neither clearly known nor clearly false, i.e. genuinely
open. This stage sharpens them: an **in-session Claude Code sub-agent** (no API call) refines
each uncertain conjecture into a precise research direction — a sharpened statement, what's
established, the open question, and one concrete next step — committed as
``graph/evaluations/research_directions.json``.

This module is the **deterministic gate** over that artifact (no model call), the same
discipline ``grounding.verify`` and ``graphstore.evaluate`` apply. It checks the artifact is
well-formed AND that every research direction is anchored to a real conjecture the evaluation
stage judged ``uncertain`` — so a direction can't be invented for a conjecture the system
never flagged as open. It closes the loop discover -> predict -> evaluate -> **investigate**.
"""

from __future__ import annotations

import json
from hashlib import sha1, sha256
from pathlib import Path

SCOPE_VERDICTS = {"promising", "narrow", "ill_posed"}
REQUIRED_FIELDS = ("precise_statement", "whats_established", "open_question", "next_step")


def _uncertain_ids(repo: Path) -> set:
    # the dependency artifact; returns None on unreadable/malformed input so verify() can
    # report it as a structured failure instead of crashing
    try:
        data = json.loads(
            (repo / "graph" / "evaluations" / "conjecture_evaluations.json").read_text())
    except (OSError, json.JSONDecodeError):
        return None
    return {e["id"] for e in data.get("evaluations", [])
            if isinstance(e, dict) and e.get("verdict") == "uncertain" and e.get("id")}


def verify(repo: Path) -> dict:
    art = repo / "graph" / "evaluations" / "research_directions.json"

    def _fail(problem: str) -> dict:
        return {"n_directions": 0, "anchored_ok": [], "scope_distribution": {},
                "problems": [problem], "passed": False}

    open_ids = _uncertain_ids(repo)
    if open_ids is None:
        return _fail("cannot read/parse conjecture_evaluations dependency")
    try:
        data = json.loads(art.read_text())
    except (OSError, json.JSONDecodeError) as ex:
        return _fail(f"cannot read/parse research_directions artifact: {ex}")
    directions = data.get("directions")
    if not isinstance(directions, list):
        return _fail("artifact has no 'directions' list")

    problems, checked, refined = [], [], []
    for d in directions:
        if not isinstance(d, dict):
            problems.append(f"a direction entry is not an object: {d!r}")
            continue
        did = d.get("id", "?")
        refined.append(did)
        # 1. anchoring: the direction must refine a conjecture the evaluation flagged uncertain
        if did not in open_ids:
            problems.append(f"{did}: not an 'uncertain'-judged conjecture {sorted(open_ids)}")
        # 2. schema
        for f in REQUIRED_FIELDS:
            if not str(d.get(f, "")).strip():
                problems.append(f"{did}: empty {f}")
        if d.get("scope_verdict") not in SCOPE_VERDICTS:
            problems.append(f"{did}: scope_verdict {d.get('scope_verdict')!r} not in {sorted(SCOPE_VERDICTS)}")
        if did in open_ids and all(str(d.get(f, "")).strip() for f in REQUIRED_FIELDS) \
                and d.get("scope_verdict") in SCOPE_VERDICTS:
            checked.append(did)

    # 3. completeness: refine EXACTLY the open set, once each (no omissions, no duplicates)
    if len(refined) != len(set(refined)):
        problems.append(f"duplicate conjecture ids in directions: {refined}")
    if set(refined) != open_ids:
        problems.append(f"directions must refine exactly the open set {sorted(open_ids)}, "
                        f"got {sorted(set(refined))}")

    dist: dict[str, int] = {}
    for d in directions:
        if isinstance(d, dict):
            dist[d.get("scope_verdict", "?")] = dist.get(d.get("scope_verdict", "?"), 0) + 1
    return {
        "n_directions": len(directions),
        "anchored_ok": checked,
        "scope_distribution": dist,
        "problems": problems,
        "passed": not problems and len(checked) == len(directions) and len(directions) > 0,
    }



def current_projection(repo: Path) -> dict:
    """Single current status reader for CLI, report and dashboard.

    The historical discovery verification stays unchanged; an old uncertain
    verdict is not current research or execution authority. Current overlay
    is additive to the same direction artifact and bound to exact historical
    payload plus the accepted correction's source files. Drift fails closed.
    """
    def reject(message):
        raise ValueError("current direction scope unavailable: "+message)
    old=verify(repo)
    if not old["passed"]:reject("historical verification failed")
    data=json.loads((repo/"graph/evaluations/research_directions.json").read_text(encoding="utf-8"))
    status=data.get("current_scope")
    if not isinstance(status,dict) or status.get("schema")!="openreasons-current-direction-scope-v1":
        reject("no exact current scope")
    origin=status.get("historical_origin",{})
    correction=status.get("accepted_correction",{})
    if (origin.get("revision")!="857b22a8ffe45fd1295c1d12b28b76ca9e348a44" or
        origin.get("path")!="graph/evaluations/research_directions.json" or
        origin.get("git_blob")!="73e06a2e4cb8096596d46a755256b907cdf41bd4" or
        origin.get("sha256")!="483c2153bfad1723ef1d95daf198402550f045f5c11a04854c3537e6d64d4d39" or
        correction.get("pr")!=75 or correction.get("revision")!=origin.get("revision")):
        reject("correction or historical origin mismatch")
    history={k:v for k,v in data.items() if k!="current_scope"}
    digest=sha256(json.dumps(history,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    if digest!="aea6fea161a48c53c217721309863c87c443e8a67d7c1a3b88fc48e732c4ea88" or origin.get("canonical_object_sha256")!=digest:
        reject("historical source payload drift")
    required={"graph/evaluations/conjecture_evaluations.json"} | {
        f"graph/src/graphstore/experiment_c{i}.py" for i in (2,4,5,7)}
    pins=status.get("source_pins")
    reviewed_pins={
        "graph/evaluations/conjecture_evaluations.json": {
            "sha256": "03b3b3a1f3180f0567fa0cf32ae9d21908827c384cec84d0c3db91e4da929585",
            "git_blob": "1b16f2ad2ef834694b5aa266779b9a7b37f8e35e"
        },
        "graph/src/graphstore/experiment_c2.py": {
            "sha256": "73fe32b8ad28571f8cdf1ea037cfbcff2306e774cdbc30d8b61af634e1fe9668",
            "git_blob": "e2022b19e8309db8f39a2148ff3233caea0ac5e4"
        },
        "graph/src/graphstore/experiment_c4.py": {
            "sha256": "7341e375aff7ffec7e994999ddff6371f3e11350df9fca2f7023b2d2dc0450cb",
            "git_blob": "2fbd4c1e6c717ada311152fc0cc67f08efe6ec17"
        },
        "graph/src/graphstore/experiment_c5.py": {
            "sha256": "0ab27550f3947d0bac16d51e13200b436830d98ccb35dd02e5efcad449b4d3e9",
            "git_blob": "2399712881022da7524d7df476dffb1ce2617746"
        },
        "graph/src/graphstore/experiment_c7.py": {
            "sha256": "2e02688e44dcdbafc42f2dfcba72be55c01922bed57b4af2203a163a2585989d",
            "git_blob": "ccc67943c0cdc7717f569b37d1a6d274abe54c85"
        }
    }
    if pins!=reviewed_pins or set(reviewed_pins)!=required:
        reject("missing, altered or unknown reviewed evidence source pin")
    for path in sorted(required):
        pin=pins[path];raw=(repo/path).read_bytes()
        if (not isinstance(pin,dict) or set(pin)!={"sha256","git_blob"} or
            sha256(raw).hexdigest()!=pin["sha256"] or
            sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()!=pin["git_blob"]):
            reject("evidence source bytes changed: "+path)
    expected={"C2":"old_scalar_identification_refuted",
              "C4":"historical_control_not_scientific_progress",
              "C5":"historical_control_not_scientific_progress",
              "C7":"historical_control_not_scientific_progress"}
    rows=status.get("directions")
    if not isinstance(rows,list) or len(rows)!=len(expected):
        reject("current scope does not cover exact historical directions")
    by_id={}
    for x in rows:
        if (not isinstance(x,dict) or set(x)!={"id","state","reason","successor_question"} or
            x["id"] in by_id or expected.get(x["id"])!=x["state"] or
            any(not isinstance(x[k],str) or not x[k].strip() for k in ("reason","successor_question"))):
            reject("unreviewed current scope or new claimed authority")
        by_id[x["id"]]=x
    if set(by_id)!=set(expected) or {d["id"] for d in history["directions"]}!=set(expected):
        reject("historical/current identities differ")
    if status.get("dispatch_status")!="no_current_research_launch":
        reject("no reviewed active dispatch transition")
    archived=[dict(historical=d,**{k:v for k,v in by_id[d["id"]].items() if k!="id"})
              for d in history["directions"]]
    return dict(active_directions=[],archived_directions=archived,
        successor_candidates=[dict(id=x["historical"]["id"],question=x["successor_question"],
            state="unresolved_candidate_not_dispatch") for x in archived],
        historical_count=len(archived),active_count=0,execution_authorized=False,
        accepted_correction=correction)

def main(argv=None) -> int:
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--historical",action="store_true",help="read the immutable historical proposed routes, not current dispatch")
    args=parser.parse_args(argv)
    here=Path(__file__).resolve().parents[2];repo=here.parent
    if args.historical:
        rep=verify(repo)
        if not rep["passed"]:raise SystemExit(f"historical discovery gate failed: {rep['problems']}")
        data=json.loads((repo/"graph/evaluations/research_directions.json").read_text())
        print(f"Historical discovery archive: {rep['n_directions']} originally uncertain directions; not current dispatch")
        for d in data["directions"]:
            print(f"  [{d['scope_verdict']}] {d['id']}: {d['precise_statement']}")
            print(f"      historical open: {d['open_question']}")
            print(f"      historical next (not active): {d['next_step']}")
        return 0
    try:current=current_projection(repo)
    except (OSError,ValueError,KeyError,TypeError) as exc:
        raise SystemExit(f"current research direction gate failed: {exc}")
    print(f"Current research dispatch: {current['active_count']} active; {current['historical_count']} historical directions")
    for d in current["archived_directions"]:
        print(f"  {d['historical']['id']}: {d['state']} — {d['reason']}")
        print(f"      unresolved successor (not dispatch): {d['successor_question']}")
    print("Historical source retained; use --historical to inspect old next steps. No execution authority.")
    return 0


if __name__=="__main__":
    import sys
    sys.exit(main())
