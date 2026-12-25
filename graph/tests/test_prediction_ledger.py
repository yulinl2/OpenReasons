"""Exact structural confirmation regressions; historical verdicts stay unchanged."""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO = ROOT.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(REPO / "analogy" / "src"))
sys.path.insert(0, str(REPO / "retrieval" / "src"))
sys.path.insert(0, str(REPO / "grounding" / "src"))

from graphstore.prediction_ledger import (_confirms_structurally, _real_papers_by_prediction,
                                          build_ledger)

LED = build_ledger(REPO)
BY_ID = {e["id"]: e for e in LED["entries"]}


def test_every_conjecture_is_judged_and_the_judge_discriminates():
    assert LED["summary"]["n_conjectures"] == len(BY_ID) >= 7
    for e in LED["entries"]:
        assert e["verdict"] in {"plausible", "uncertain", "implausible"}
    # not a rubber stamp: at least one rejected, at least one accepted
    assert LED["summary"]["implausible"] >= 1 and LED["summary"]["plausible"] >= 1


def test_every_uncertain_conjecture_is_refined_and_experimented():
    uncertain = [e for e in LED["entries"] if e["verdict"] == "uncertain"]
    assert uncertain
    for e in uncertain:
        assert e["refined_into"] is not None, e["id"]
        assert e["experiment"] and e["experiment"].startswith("graphstore.experiment_"), e["id"]
    # the count is self-consistent
    assert LED["summary"]["refined_into_directions"] == LED["summary"]["backed_by_experiment"] \
        == len(uncertain)


def test_c6_is_retained_as_candidate_not_exact_confirmation():
    c6 = BY_ID["C6"]
    assert c6["verdict"] == "plausible"
    assert c6["confirmed_by"] is None
    assert c6["confirmation_candidates"] == [
        {"paper": "adaptive_conformal_inference", "structurally_verified": False}]
    assert LED["summary"]["confirmed_by_real_paper"] == 0
    assert LED["summary"]["with_confirmation_candidates"] == 1
    assert _real_papers_by_prediction(REPO).get("C6") == "adaptive_conformal_inference"
    assert not _confirms_structurally(
        REPO, "adaptive_conformal_inference",
        "CAUSE(BOUNDED_GRADIENTS(skolem:the_losses, the_weights), NO_REGRET(cal_test, the_weights))",
        source_target="arxiv-2006.06138-main")


def test_confirmation_is_a_real_structural_check_not_a_metadata_claim():
    # verify the verifier: a paper WITHOUT the predicted mechanism must not be "confirmed".
    # source_target is the paper itself and the projection has no skolem, so the gate gets
    # past its early returns and has to compare the paper's facts.
    missing = "CAUSE(BOUNDED_GRADIENTS(the_losses, the_weights), NO_REGRET(cal_test, the_weights))"
    assert not _confirms_structurally(
        REPO, "nesterov_acceleration", missing, source_target="nesterov_acceleration")
    # positive control through the same path: a fact the ACI paper does state is accepted
    stated = "NO_REGRET(the_play, the_rounds)"
    assert _confirms_structurally(
        REPO, "adaptive_conformal_inference", stated,
        source_target="adaptive_conformal_inference")
    # and a nonexistent paper is not confirmed
    assert not _confirms_structurally(
        REPO, "no_such_paper", "NO_REGRET(x, y)", source_target="no_such_paper")


def test_plausible_but_unconfirmed_predictions_stay_open():
    # C1 (conformal has a fixed point) is plausible but not tied to an ingested paper -> open
    c1 = BY_ID["C1"]
    assert c1["verdict"] == "plausible" and c1["confirmed_by"] is None


def _paper(tmp_path, name, facts, groundings=None):
    folder = tmp_path / "grounding" / "dgroups"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / (name + ".json")).write_text(json.dumps({
        "_provenance": {"predicted_by": "C1"},
        "target": {"name": name, "facts": facts,
                   "groundings": groundings if groundings is not None else
                   {"a": "first entity", "b": "second entity", "c": "third entity"}},
    }))


def test_exact_scoped_nested_relation_requires_ordered_arguments(tmp_path):
    exact = ["CAUSE", ["BOUNDED_GRADIENTS", "a", "b"], ["NO_REGRET", "c", "b"]]
    claim = "CAUSE(BOUNDED_GRADIENTS(a, b), NO_REGRET(c, b))"
    _paper(tmp_path, "target", [exact])
    assert _confirms_structurally(tmp_path, "target", claim, source_target="target")
    assert not _confirms_structurally(tmp_path, "target", claim, source_target="other")
    assert not _confirms_structurally(tmp_path, "target", claim)
    assert not _confirms_structurally(tmp_path, "target", claim + " garbage", source_target="target")
    assert not _confirms_structurally(tmp_path, "target", "CAUSE(BOUNDED_GRADIENTS(b,a),NO_REGRET(c,b))",
                                      source_target="target")
    _paper(tmp_path, "target", [["NO_REGRET", "c", "b"],
                               ["CAUSE", ["NO_REGRET", "c", "b"], ["COVERAGE", "a", "b"]]])
    assert not _confirms_structurally(tmp_path, "target", claim, source_target="target")


def test_unresolved_skolem_and_missing_grounding_fail_closed(tmp_path):
    _paper(tmp_path, "target", [["R", "skolem:a", "b"], ["R", "a", "b"]],
           {"skolem:a": "unknown entity", "a": "first"})
    assert not _confirms_structurally(tmp_path, "target", "R(skolem:a,b)", source_target="target")
    assert not _confirms_structurally(tmp_path, "target", "R(a,b)", source_target="target")


def test_explicit_equivalence_requires_trusted_verifier_and_exact_binding(tmp_path):
    fact = ["R", "b", "a"]
    _paper(tmp_path, "candidate", [fact])
    cert = {"source_target": "source", "projection": "R(a,b)",
            "candidate_target": "candidate", "candidate_fact": fact,
            "proof": {"fixture": "checked symmetry proof"}}
    def verify_fixture(proof):
        # Test double for an external proof kernel, not a production theorem.
        return proof == cert
    call = dict(source_target="source", equivalence_proof=cert)
    assert not _confirms_structurally(tmp_path, "candidate", "R(a,b)", **call)
    assert not _confirms_structurally(tmp_path, "candidate", "R(a,b)", **call,
                                      verify_equivalence=lambda p: False)
    assert _confirms_structurally(tmp_path, "candidate", "R(a,b)", **call,
                                  verify_equivalence=verify_fixture)
    # Even a permissive verifier cannot approve a certificate for the wrong claim.
    assert not _confirms_structurally(tmp_path, "candidate", "R(a,c)", **call,
                                      verify_equivalence=lambda p: True)


def test_ambiguous_duplicate_namespace_fails_closed(tmp_path):
    _paper(tmp_path, "target", [["R", "a", "b"]])
    folder = tmp_path / "grounding" / "dgroups"
    (folder / "duplicate.json").write_text((folder / "target.json").read_text())
    assert not _confirms_structurally(tmp_path, "target", "R(a,b)", source_target="target")
