# 猜数字小游戏 + Python 学习记录

> **不想装 Python？** [下载 Windows 单文件版](https://github.com/shamaya90/python-week1/releases/latest)（`gui.exe`，双击即玩）
>
> 源码运行：`python gui.py`（窗口版）或 `python game.py`（终端版）。

## 目录结构

| 目录 | 内容 | 状态 |
|---|---|---|
| `d8/` | 拆模块：`game.py` / `storage.py` / `ui.py` + 自测 | 9/9 通过 |
| `d9/` | 入口保护：三个文件各加 `if __name__ == "__main__":` | 8/8 通过 |
| `d10/` | 日志：`logging` 写 `game.log` | 9/9 通过 |
| `d11/` | 测试入门：给 `storage.py` 写 pytest 用例 | 3 passed |
| `d13/` | 重构：删重复、提常量、函数 ≤20 行 | 4/4 通过 |
| `game.py` / `gui.py` / `api.py` … | 第 1 周的练习（猜数字、tkinter 窗口、requests 调 API） | 已完成 |

## 怎么跑

```bash
python gui.py            # 窗口版猜数字
python game.py           # 终端版
python d13/验收.py        # 跑重构课的验收（4 项）
cd d11 && python -m pytest -q   # 跑 storage 的单元测试
```

## 第 2 周学到了什么

- **拆模块**：`game` 只管流程、`storage` 只管文件、`ui` 只管输入输出
- **入口保护**：`if __name__ == "__main__":` 让「直接运行」和「被 import」分开
- **日志**：`logging.basicConfig` 放在入口里，模块内只 `getLogger`；`level=DEBUG` 才能看到 debug
- **测试**：pytest 按 `test_*.py` / `test_*` 发现用例；`assert` 后面必须是能真假的判断
- **重构**：先让测试绿，再动刀；每改一处跑一次

## 它是什么

一个在终端里玩的猜数字游戏，记录每局猜了几次。

1. 程序随机生成 1–100 之间的数；
2. 你输入猜测，它告诉你「大了」还是「小了」；
3. 猜中后显示猜了几次，并把这一局记到 CSV；
4. 每局结束统计历史平均次数。

## 为什么写它

练函数、文件读写、循环和模块化，顺便看看自己平均要猜几次。
