"""D9 自测：python 自测.py

验六件事：
1) 三个文件都能被 import，而且**一点动静都没有**（不打印、不要求输入、不卡住）
2) 三个文件里都有真·入口保护（不是写在注释里的那种）
3) 直接运行 storage.py 会打印统计
4) 直接运行 game.py 能玩完一局（喂 1..100，总会中）
5) 直接运行 ui.py 会演示一次输入输出
6) 成绩文件只有表头时，show_stats() 返回「还没有记录」而不是崩
"""
import subprocess
import sys
from pathlib import Path

这里 = Path(__file__).parent
PY = sys.executable

ok = 0
总 = 0


def 检查(名称, 条件, 实际=""):
    global ok, 总
    总 += 1
    if 条件:
        ok += 1
        print(f"[OK]   {名称}")
    else:
        print(f"[失败] {名称}  实际={实际!r}")


def 跑(代码, 输入="", 超时=25):
    """在 d9 目录里跑一段 python，返回 (退出码, stdout, stderr)。"""
    try:
        p = subprocess.run(
            [PY, "-c", 代码],
            cwd=str(这里),
            input=输入,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=超时,
        )
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "超时（很可能在等 input）"


def 有入口保护(源码):
    """真的有一行 if __name__ == ...，不是被 # 注释掉的那种。"""
    for 行 in 源码.splitlines():
        干净 = 行.strip()
        if 干净.startswith("#"):
            continue
        if 干净.startswith("if __name__") and "__main__" in 干净:
            return True
    return False


# 1. import 不能有副作用
码, 输出, 错 = 跑("import storage, ui, game")
检查("import 三个模块不打印任何东西", 码 == 0 and 输出.strip() == "", 输出.strip()[:80] or 错.strip()[:80])

# 2. 静态检查入口保护
for 名 in ["storage.py", "ui.py", "game.py"]:
    检查(f"{名} 有入口保护", 有入口保护((这里 / 名).read_text(encoding="utf-8")))

# 3. 直接运行 storage.py
码, 输出, 错 = 跑("import runpy;runpy.run_path('storage.py', run_name='__main__')")
检查("直接运行 storage.py 有输出", 码 == 0 and 输出.strip() != "", 输出.strip()[:60] or 错.strip()[:80])

# 4. 直接运行游戏（喂 1..100，必中）
喂 = "".join(f"{i}\n" for i in range(1, 101))
码, 输出, 错 = 跑("import runpy;runpy.run_path('game.py', run_name='__main__')", 输入=喂)
检查("直接运行 game.py 能玩完一局", 码 == 0 and "猜对了" in 输出, 输出.strip()[-80:] or 错.strip()[:80])

# 5. 直接运行 ui.py
码, 输出, 错 = 跑("import runpy;runpy.run_path('ui.py', run_name='__main__')", 输入="42\n")
检查("直接运行 ui.py 有演示", 码 == 0 and "42" in 输出, 输出.strip()[:60] or 错.strip()[:80])

# 6. 只有表头时的保护
码, 输出, 错 = 跑(
    "import storage;"
    "storage.CSV.write_text('time,times\\n', encoding='utf-8');"
    "print(storage.show_stats())"
)
检查("空成绩时 show_stats 返回「还没有记录」", 码 == 0 and "还没有记录" in 输出, 输出.strip()[:80] or 错.strip()[:80])

print(f"\n{ok}/{总} 项通过")
