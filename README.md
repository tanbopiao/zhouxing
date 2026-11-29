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
