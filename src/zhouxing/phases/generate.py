"""第二段 · 变：生成候选变体。至少 2 个变体 + 1 个 wild card。"""
from __future__ import annotations
import itertools
from typing import Any, Callable, Dict, List

Variant = Callable[[Dict[str, Any]], Dict[str, Any]]


def generate(ctx: Dict[str, Any], n_min: int = 2, wild: bool = True) -> List[Dict[str, Any]]:
    """从变体储备取候选；储备为空时生成占位变体保证最低数量。"""
    pool: List[Variant] = list(ctx.get("variant_pool", []))
    variants: List[Dict[str, Any]] = []
    for i, fn in enumerate(pool):
        variants.append({"id": f"v{i+1}", "apply": fn, "wild": False})
    while len(variants) < n_min:
        variants.append({
            "id": f"p{len(variants)+1}",
            "apply": lambda s: dict(s),
            "wild": False,
        })
    if wild:
        variants.append({"id": "wild", "apply": lambda s: dict(s, wild=True), "wild": True})
    return variants
