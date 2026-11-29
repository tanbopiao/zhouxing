"""第三段 · 筛：硬筛门淘汰不合格，软筛门评分排序。"""
from __future__ import annotations
from typing import Any, Callable, Dict, List

# 硬筛门：接收当前状态，返回 False 即淘汰该变体
HardGate = Callable[[Dict[str, Any]], bool]
# 软筛门：给变体打分，越高越优
SoftScore = Callable[[Dict[str, Any]], float]


def screen(ctx: Dict[str, Any], variants: List[Dict[str, Any]]) -> Dict[str, Any]:
    hard_gates: List[HardGate] = list(ctx.get("hard_gates", []))
    soft_score: SoftScore = ctx.get("soft_score") or (lambda v: 0.0)
    state = ctx.get("state") or {}
    passed, rejected = [], []
    for v in variants:
        if all(gate(state) for gate in hard_gates):
            passed.append(dict(v, score=soft_score(v)))
        else:
            rejected.append(v)
    passed.sort(key=lambda v: -v["score"])
    return {"passed": passed, "rejected": rejected}
