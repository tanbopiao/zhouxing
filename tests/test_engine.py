"""周行六段闭环测试。"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from zhouxing.engine import ZhouXingEngine
from zhouxing.ledger import Ledger


def test_six_phase_cycle():
    import uuid
    ledger = Ledger(os.path.join(os.path.dirname(__file__), f"test_ledger_{uuid.uuid4().hex[:8]}.jsonl"))
    engine = ZhouXingEngine(ctx={"variant_pool": [], "hard_gates": [], "soft_score": lambda v: 1.0}, ledger=ledger)
    results = engine.run(rounds=3)
    assert len(results) == 3
    assert all(r["verdict"]["healthy"] for r in results)
    assert engine.ledger.seq == 3


def test_hard_gate_rejects():
    engine = ZhouXingEngine(ctx={"variant_pool": [], "hard_gates": [lambda s: False]})
    r = engine.run_round(1)
    assert r["screened"]["passed"] == []
    assert len(r["screened"]["rejected"]) == 3  # 2 占位 + 1 wild
