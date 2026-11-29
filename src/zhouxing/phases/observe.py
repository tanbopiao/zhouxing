"""第一段 · 感：读取状态与台账，形成本轮输入。"""
from __future__ import annotations
from typing import Any, Dict


def observe(ctx: Dict[str, Any]) -> Dict[str, Any]:
    """从上下文取本轮可观察状态。缺省时给空轮次输入。"""
    state = ctx.get("state") or {}
    return {
        "round": ctx.get("round", 0),
        "signals": state.get("signals", []),
        "counterexamples": state.get("counterexamples", []),
        "open_questions": state.get("open_questions", []),
    }
