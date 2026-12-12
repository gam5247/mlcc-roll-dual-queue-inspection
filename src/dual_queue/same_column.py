"""Run the three comparisons of Table IV on a user's own registered score maps.

Each physical block has a (strip, column group, row ordinal) key shared by
both passes. The ordinal must be assigned before filtering unavailable rows.
Detector inference and registration are outside this module.
"""
from collections import defaultdict
from collections.abc import Callable, Iterable
from dataclasses import dataclass

import numpy as np

from .allocation import local_maxima, merge_queues
from .qualification import delta_r, difference_maps, wrong_object_partners

Block = tuple[int, int, int]


@dataclass(frozen=True)
class Comparison:
    targets: tuple[Block, ...]
    banks: tuple[tuple[tuple[Block, ...], ...], ...]
    cross: tuple[int, ...]
    substitute: tuple[int, ...]


def plan_references(targets: Iterable[Block], eligible: Iterable[Block]) -> Comparison:
    """Specify the comparison without reading scores or labels.

    Use equal target counts in all groups of a strip. Keep measured row
    ordinals so that filtering cannot change distance, order or parity.
    """
    ordered=tuple(sorted(targets))
    excluded=set(ordered)
    if not ordered or len(excluded)!=len(ordered):
        raise ValueError("Supply distinct targets")
    groups=defaultdict(list)
    for i,(s,c,_) in enumerate(ordered):
        groups[s,c].append(i)
    available=defaultdict(list)
    for b in set(eligible)-excluded:
        available[b[0],b[1],b[2]%2].append(b)
    banks=[]
    for side in range(2):
        selected=[]
        for s,c,row in ordered:
            possible=available[s,c,1-side]
            if len(possible)<6:
                raise ValueError(f"Group {(s,c)} lacks six eligible donors on pass {side}")
            selected.append(tuple(sorted(possible,key=lambda b:(abs(b[2]-row),b[2]))[:6]))
        banks.append(tuple(selected))
    cross=[-1]*len(ordered)
    for strip in sorted({k[0] for k in groups}):
        by_column=[idx for (s,_),idx in groups.items() if s==strip]
        sizes={len(idx) for idx in by_column}
        if len(by_column)<2 or len(sizes)!=1 or min(sizes)<2:
            raise ValueError("Need at least two groups per strip with equal counts of at least two targets")
        for j,src in enumerate(by_column):
            dst=by_column[(j+len(by_column)//2)%len(by_column)]
            for a,b in zip(src,dst):
                cross[a]=b
    shift=wrong_object_partners(ordered,[t[:2] for t in ordered])
    return Comparison(ordered,tuple(banks),tuple(cross),tuple(shift))


def inspect_scores(plan: Comparison, read_map: Callable[[int,Block],np.ndarray],
                   mask: np.ndarray, k: int, suppression: float=8, tolerance: float=6):
    """Return raw, cross-column and matched results at the same review budget.

    read_map(pass_index, key) must return a fixed 2D score map for that view.
    It can use an array, a cache or memory-mapped data. Pass indices are 0,1.
    Each returned list contains rows (score, index in plan.targets, y, x).
    """
    mask=np.asarray(mask,dtype=bool)
    if mask.ndim!=2 or not mask.any() or k<1 or min(suppression,tolerance)<0:
        raise ValueError("Invalid mask, list length or radius")
    def read(side,key):
        x=np.asarray(read_map(side,key),dtype=np.float32)
        if x.shape!=mask.shape or not np.isfinite(x[mask]).all():
            raise ValueError("Expected finite scores over the common region of interest")
        return x
    def one_pass(side):
        chunks={arm:[] for arm in ("A0","A2","A4")}
        for i,t in enumerate(plan.targets):
            query=read(side,t)
            for arm,j in (("A0",None),("A2",plan.cross[i]),("A4",i)):
                if j is None:
                    image=query
                else:
                    bank=np.stack([read(side,b) for b in plan.banks[side][j]])
                    image=difference_maps(query,bank)
                p=local_maxima(image,mask)
                chunks[arm].append(np.column_stack((p[:,0],np.full(len(p),i),p[:,1:])))
        for arm,items in chunks.items():
            p=np.concatenate(items,axis=0)
            order=np.lexsort((p[:,3],p[:,2],p[:,1],-p[:,0]))
            marks=merge_queues([p[order]],[1],radius=suppression,max_marks=k)[0]
            if len(marks)!=k:
                raise ValueError(f"{arm}: fewer than {k} accepted peaks on pass {side}")
            grouped=[[] for _ in plan.targets]
            for _,idx,y,x in marks:
                grouped[int(idx)].append((y,x))
            yield arm,(marks,[np.array(a).reshape(-1,2) for a in grouped])
    runs=[dict(one_pass(side)) for side in (0,1)]
    results={}
    for arm in runs[0]:
        (a,x),(b,y)=(run[arm] for run in runs)
        results[arm]={**delta_r(x,y,plan.substitute,tolerance),"first":a,"second":b}
    return results
