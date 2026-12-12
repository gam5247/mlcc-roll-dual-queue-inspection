import numpy as np
import pytest
from dual_queue.same_column import inspect_scores, plan_references


def test_two_pass_controls():
    keys=[(0,c,r) for c in range(3) for r in range(18)]
    targets=[k for k in keys if k[2] in (4,9)]
    plan=plan_references(reversed(targets),keys)
    assert plan.cross==(2,3,4,5,0,1)
    assert plan.substitute==(1,0,3,2,5,4)
    pools=[set(b for row in banks for b in row) for banks in plan.banks]
    assert not pools[0]&pools[1] and not set(targets)&set.union(*pools)
    assert all(b[2]%2==1-s for s,bank in enumerate(pools) for b in bank)
    def score(side,key):
        _,c,r=key
        x=np.zeros((40,40))
        x[4,c*10+4]=10
        if key in targets:
            x[25,4 if r==4 else 25]=5
        return x
    result=inspect_scores(plan,score,np.ones((40,40)),k=6)
    assert result["A0"]["R_same"]==result["A4"]["R_same"]==1
    assert result["A0"]["R_wrong"]==result["A2"]["R_wrong"]==1
    assert result["A4"]["R_wrong"]==0
    with pytest.raises(ValueError,match="fewer"):
        inspect_scores(plan,score,np.ones((40,40)),k=200)


def test_invalid_design():
    keys=[(1,c,r) for c in [0,1] for r in range(40)]
    with pytest.raises(ValueError,match="distinct"):
        plan_references([keys[0],keys[0]],keys)
    with pytest.raises(ValueError,match="eligible"):
        plan_references(keys,keys)
    with pytest.raises(ValueError,match="equal counts"):
        plan_references([keys[i] for i in (0,1,2,40,41)],keys)
