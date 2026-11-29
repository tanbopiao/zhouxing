"""第四段 · 稳：稳态盘点，确认系统未失稳。"""
from __future__ import annotations
from typing import Any, Dict


def stabilize(ctx: Dict[str, Any], passed: list) -> Dict[str, Any]:
    """盘点本轮通过变体后的稳态指标。指标越界即失稳。"""
    limits = ctx.get("stability_limits") or {}
    metrics = dict(ctx.get("metrics") or {})
    metrics["variants_passed"] = len(passed)
    breaches = {k: v for k, v in metrics.items() if k in limits and v > limits[k]}
    return {"metrics": metrics, "stable": not breaches, "breaches": breaches}
