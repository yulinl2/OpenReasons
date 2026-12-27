"""Historical archive/current scope contract; no experiment dispatch."""
import json
from pathlib import Path
import shutil
import pytest
from graphstore import discover

REPO=Path(__file__).resolve().parents[2]
DIRECTIONS="graph/evaluations/research_directions.json"
EVALUATIONS="graph/evaluations/conjecture_evaluations.json"
C2="graph/src/graphstore/experiment_c2.py"

def test_actual_current_and_historical_cli(capsys):
    hist=discover.verify(REPO)
    assert hist["passed"] and hist["n_directions"]==4
    view=discover.current_projection(REPO)
    assert view["active_directions"]==[] and view["active_count"]==0
    assert view["historical_count"]==4 and not view["execution_authorized"]
    assert view["archived_directions"][0]["state"]=="old_scalar_identification_refuted"
    assert set(x["id"] for x in view["successor_candidates"])=={"C2","C4","C5","C7"}
    assert all(x["state"]=="unresolved_candidate_not_dispatch" for x in view["successor_candidates"])
    assert discover.main([])==0
    now=capsys.readouterr().out
    assert "0 active; 4 historical" in now and "unresolved successor (not dispatch)" in now
    assert "historical next (not active)" not in now
    assert discover.main(["--historical"])==0
    old=capsys.readouterr().out
    assert old.count("historical next (not active)")==4

def _copy_sources(tmp_path):
    for path in (DIRECTIONS,EVALUATIONS,*[
            f"graph/src/graphstore/experiment_c{i}.py" for i in (2,4,5,7)]):
        p=tmp_path/path;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(REPO/path,p)
    return tmp_path

def test_current_projection_fails_closed_on_source_drift(tmp_path):
    p=_copy_sources(tmp_path)
    assert discover.current_projection(p)["active_count"]==0
    for rel in (EVALUATIONS,C2):
        f=p/rel;raw=f.read_bytes();f.write_bytes(raw+b"\n")
        with pytest.raises(ValueError): discover.current_projection(p)
        f.write_bytes(raw)
    f=p/DIRECTIONS;data=json.loads(f.read_text())
    data["directions"][0]["next_step"]+=" altered historical source"
    f.write_text(json.dumps(data))
    with pytest.raises(ValueError): discover.current_projection(p)

def test_current_scope_cannot_promote_by_status_or_repin(tmp_path):
    p=_copy_sources(tmp_path);f=p/DIRECTIONS;raw=f.read_text()
    data=json.loads(raw);data["current_scope"]["directions"][0]["state"]="active";f.write_text(json.dumps(data))
    with pytest.raises(ValueError):discover.current_projection(p)
    data=json.loads(raw);data["current_scope"]["accepted_correction"]["pr"]=999;f.write_text(json.dumps(data))
    with pytest.raises(ValueError):discover.current_projection(p)
    import hashlib
    data=json.loads(raw);g=p/C2;b=g.read_bytes()+b"\n";g.write_bytes(b)
    data["current_scope"]["source_pins"][C2]={
        "sha256":hashlib.sha256(b).hexdigest(),"git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}
    f.write_text(json.dumps(data))
    with pytest.raises(ValueError):discover.current_projection(p)
