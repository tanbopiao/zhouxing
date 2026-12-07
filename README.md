# 周行 · zhouxing

> 铭文：周行不殆，演化不息

IEE（Iterative Evolution Engine）迭代演化引擎。道统出自《道德经》「周行而不殆」：
系统按固定节律循环运转，每轮经过六段闭环，永不停止。

## 逻辑本体

一个演化过程 = 无限轮次 × 每轮六段闭环：

| 段 | 名 | 职责 |
|---|---|---|
| 一 | 感 observe | 读取状态与台账，形成本轮输入 |
| 二 | 变 generate | 生成候选变体（含 wild card） |
| 三 | 筛 screen | 硬筛门淘汰不合格，软筛门评分排序 |
| 四 | 稳 stabilize | 稳态盘点，确认系统未失稳 |
| 五 | 归 archive | 三道闸归档，失败入反例库 |
| 六 | 察 introspect | 健康自检，输出本轮结论 |

## 架构

```
src/zhouxing/
├── engine.py      # 六段闭环调度器（周行主循环）
├── ledger.py      # 只追加账本
├── cli.py         # 命令行入口
└── phases/        # 六段阶段算子
    ├── observe.py / generate.py / screen.py
    ├── stabilize.py / archive.py / introspect.py
```

## 用法

```bash
python -m zhouxing --rounds 3
```

## 算子注册

- `zhouxing.cycle.v1` —— 一轮六段闭环
- `zhouxing.observe.v1` / `generate.v1` / `screen.v1` / `stabilize.v1` / `archive.v1` / `introspect.v1`

---

<!-- daotong-oss -->
## Open Source · 开源信息

**English**: 周行 (zhouxing) — part of the ZONGYUAN Daotong operator suite. IEE 迭代演化引擎：无限轮次 × 每轮六段闭环（感变筛稳归察），账本只追加故不殆。 Ships with a zero-dependency MCP server (stdio JSON-RPC 2.0).

- **License / 许可证**: MIT
- **快速开始 / Quick Start**: `python3 mcp_server.py`（MCP stdio：initialize → tools/list → tools/call，无外部依赖）
- **算子 / Operators**: `zhouxing.cycle.v1`, `zhouxing.observe.v1`, `zhouxing.generate.v1`, `zhouxing.screen.v1`, `zhouxing.stabilize.v1`, `zhouxing.archive.v1`, `zhouxing.introspect.v1`
- **MCP 工具 / Tools**: `run_round`
- **关键词 / Keywords**: 道统、宗源、MCP、Model-Context-Protocol、AI-Agent、算子、ZONGYUAN、zhouxing、周行
- **总目录 / Catalog**: https://www.huodouai.com/daotong/ ｜ [机器可读目录](https://www.huodouai.com/daotong/daotong-catalog.json) ｜ [Agent 入口](https://www.huodouai.com/daotong/llms.txt)
- **仓库 / Repos**: https://cnb.cool/zongyuanroot/zhouxing

---

## 标准锚定 · Xuanji

本仓属火斗云智AIOS体系，标准锚定璇玑总仓：
- 正源（鲸智社区·中国信通院）：<https://aihub.caict.ac.cn/codes/ZONGYUANROOT/xuanji>
- 工程镜像（GitHub）：<https://github.com/tanbopiao/xuanji>

任何未带本锚点、且无璇玑总仓名录对应的「璇玑体系作品」均非本仓。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->
