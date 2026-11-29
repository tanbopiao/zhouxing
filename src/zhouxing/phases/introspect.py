"""第六段 · 察：健康自检，输出本轮结论。"""
from __future__ import annotations
from typing import Any, Dict


def introspect(ctx: Dict[str, Any], result: Dict[str, Any]) -> Dict[str, Any]:
    """自检本轮健康度：有归档即健康，连续空转需预警。"""
    archived = result.get("archived", [])
    return {
        "healthy": bool(archived) or result.get("counterexamples") is not None,
        "archived_count": len(archived),
        "verdict": "本轮有产出" if archived else "本轮空转，仅反例入库",
    }
