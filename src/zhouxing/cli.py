"""命令行入口：python -m zhouxing --rounds N"""
from __future__ import annotations
import argparse
from .engine import ZhouXingEngine


def main() -> None:
    parser = argparse.ArgumentParser(prog="zhouxing", description="周行 · IEE 迭代演化引擎")
    parser.add_argument("--rounds", type=int, default=1, help="运转轮数")
    parser.add_argument("--ledger", default="ledger.jsonl", help="账本路径")
    args = parser.parse_args()
    engine = ZhouXingEngine(ledger_path := args.ledger and __import__("zhouxing.ledger", fromlist=["Ledger"]).Ledger(args.ledger))
    for r in engine.run(args.rounds):
        print(f"第{r['round']}轮：{r['verdict']['verdict']}")


if __name__ == "__main__":
    main()
