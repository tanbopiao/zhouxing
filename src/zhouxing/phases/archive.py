"""第五段 · 归：三道闸归档，失败入反例库。"""
from __future__ import annotations
from typing import Any, Dict


def archive(ctx: Dict[str, Any], screened: Dict[str, Any], stable: bool) -> Dict[str, Any]:
    """三道闸：唯一真值、账本只追加、合并经放行。未过闸的进反例库。"""
    if not stable:
        return {"archived": [], "counterexamples": [v["id"] for v in screened["passed"]]}
    archived = [v["id"] for v in screened["passed"] if v.get("score", 0) > 0]
    counterexamples = [v["id"] for v in screened["rejected"]]
    counterexamples += [v["id"] for v in screened["passed"] if v.get("score", 0) <= 0]
    return {"archived": archived, "counterexamples": counterexamples}
