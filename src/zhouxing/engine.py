"""周行主循环：六段闭环调度器。"""
from __future__ import annotations
from typing import Any, Dict, List
from .ledger import Ledger
from .phases.observe import observe
from .phases.generate import generate
from .phases.screen import screen
from .phases.stabilize import stabilize
from .phases.archive import archive
from .phases.introspect import introspect


class ZhouXingEngine:
    """周行不殆：按轮次驱动六段闭环，账本只追加。"""

    def __init__(self, ctx: Dict[str, Any] | None = None, ledger: Ledger | None = None) -> None:
        self.ctx: Dict[str, Any] = ctx or {}
        self.ledger = ledger or Ledger()

    def run_round(self, round_no: int) -> Dict[str, Any]:
        ctx = dict(self.ctx, round=round_no)
        observed = observe(ctx)                                   # 一 · 感
        variants = generate(ctx)                                  # 二 · 变
        screened = screen(ctx, variants)                          # 三 · 筛
        stable = stabilize(ctx, screened["passed"])               # 四 · 稳
        archived = archive(ctx, screened, stable["stable"])       # 五 · 归
        verdict = introspect(ctx, archived)                       # 六 · 察
        self.ledger.append("cycle", {
            "round": round_no,
            "observed": observed,
            "variants": len(variants),
            "passed": len(screened["passed"]),
            "stable": stable["stable"],
            "archived": archived,
            "verdict": verdict["verdict"],
        })
        return {"round": round_no, "screened": screened, "archived": archived, "verdict": verdict}

    def run(self, rounds: int = 1) -> List[Dict[str, Any]]:
        """周行不殆：连续运转 rounds 轮。"""
        return [self.run_round(r) for r in range(1, rounds + 1)]
