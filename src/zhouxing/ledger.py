"""只追加账本：账本只增不覆盖，条目一旦写入不可更改。"""
from __future__ import annotations
import json, time
from pathlib import Path
from typing import Any, Dict, List


class Ledger:
    """Append-only ledger. 每条记录带单调序号与时间戳。"""

    def __init__(self, path: str | Path = "ledger.jsonl") -> None:
        self._path = Path(path)
        self._entries: List[Dict[str, Any]] = []
        if self._path.exists():
            for line in self._path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    self._entries.append(json.loads(line))

    @property
    def seq(self) -> int:
        return len(self._entries)

    def append(self, kind: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        entry = {
            "seq": self.seq + 1,
            "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "kind": kind,
            "payload": payload,
        }
        self._entries.append(entry)
        self._path.parent.mkdir(parents=True, exist_ok=True)
        with self._path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry

    def all(self) -> List[Dict[str, Any]]:
        return list(self._entries)

    def by_kind(self, kind: str) -> List[Dict[str, Any]]:
        return [e for e in self._entries if e["kind"] == kind]
