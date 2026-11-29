---
name: zhouxing
description: 周行（zhouxing）道统算子，提供 `run_round`。当需要让系统按固定节律循环演化、每轮走完感-变-筛-稳-归-察六段闭环时使用，如迭代推进、进化循环、周期性复盘时使用。属宗源体系道统定名算子谱，支持 MCP stdio 与本地 Python 两种调用方式。
license: MIT
---

# 周行 · zhouxing
> 铭文：周行不殆，演化不息


## 何时使用

- 需要让系统按固定节律循环演化、每轮走完感-变-筛-稳-归-察六段闭环时使用，如迭代推进、进化循环、周期性复盘
- 任务涉及宗源体系道统算子的调用与编排时。

## 算子清单

| 算子 | 说明 |
|---|---|
| `run_round` | 周行运转一轮六段闭环 |

## 调用方式

### 方式一：MCP stdio 服务（推荐）

```bash
python3 <仓库路径>/mcp_server.py
```

协议为 JSON-RPC 2.0 over stdio，流程：`initialize` → `tools/list` → `tools/call`。无外部依赖，Python 3.9+ 直接运行。

### 方式二：本地 Python 直接调用

```python
import sys; sys.path.insert(0, "<仓库路径>/src/<包名>")
from core import DISPATCH  # 或具体算子函数
```

## 示例

以 MCP 调用 `run_round` 为例：

```json
{"jsonrpc": "2.0", "id": 3, "method": "tools/call",
  "params": {"name": "run_round", "arguments": {}}}
```

## 注意

- 算子执行结果以返回值为准，不自述完成。
- 本技能属工程落地层，位阶低于元法则与纪律层；与中枢权威冲突时以中枢为准。
