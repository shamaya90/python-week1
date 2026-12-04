"""D10 自测：python 自测.py

验八件事：
1) import 三个模块**不创建** game.log（配置只在入口做）
2) game.py 里取了 logger；basicConfig 写在入口保护里
3) 直接跑一局，game.log 会生成
4) 每一行都带时间戳（格式 2026-11-25 19:00:00）
5) 有一行 INFO 记了「猜中」和次数
6) 有 DEBUG 行（说明 level 真的是 DEBUG）
7) 再跑一局是**追加**，不是覆盖
8) 中文没乱码（能按 utf-8 读到「猜中」）
"""
import re
import subprocess
import sys
from pathlib import Path

这里 = Path(__file__).parent
PY = sys.executable
LOG = 这里 / "game.log"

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


def 跑(代码, 输入="", 超时=30):
    p = subprocess.run(
        [PY, "-c", 代码], cwd=str(这里), input=输入,
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=超时,
    )
    return p.returncode, p.stdout, p.stderr


if LOG.exists():
    LOG.unlink()

# 1. import 不该建日志文件
码, 输出, 错 = 跑("import game, storage, ui")
检查("import 不创建 game.log", not LOG.exists(), "文件被创建了" if LOG.exists() else 错.strip()[:80])

# 2. 静态检查（注释里的不算，先把 # 开头的行去掉）
源码 = (这里 / "game.py").read_text(encoding="utf-8")
真代码 = "\n".join(l for l in 源码.splitlines() if not l.strip().startswith("#"))
检查("game.py 取了 logger", "getLogger" in 真代码)
检查("basicConfig 在入口保护里",
     bool(re.search(r"if __name__\s*==\s*['\"]__main__['\"]", 真代码)) and "basicConfig" in 真代码,
     "没找到如果是注释或缺失")

# 3-6. 跑一局
喂 = "".join(f"{i}\n" for i in range(1, 101))
码, 输出, 错 = 跑("import runpy;runpy.run_path('game.py', run_name='__main__')", 输入=喂)
检查("跑一局后生成 game.log", LOG.exists(), 错.strip()[-120:] or 输出.strip()[-80:])

内容 = LOG.read_text(encoding="utf-8") if LOG.exists() else ""
行 = [l for l in 内容.splitlines() if l.strip()]
检查("每行带时间戳", bool(行) and all(re.match(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}(,\d{3})? ", l) for l in 行),
     行[0] if 行 else "没有日志")
检查("有 INFO 的「猜中」行", any("INFO" in l and "猜中" in l for l in 行),
     "；".join(行[-2:])[:120] or "没有日志")
检查("有 DEBUG 行", any("DEBUG" in l for l in 行), "；".join(行[:2])[:120] or "没有日志")
检查("中文没乱码", "猜中" in 内容)

# 7. 追加
前 = len(行)
跑("import runpy;runpy.run_path('game.py', run_name='__main__')", 输入=喂)
后 = len([l for l in LOG.read_text(encoding="utf-8").splitlines() if l.strip()]) if LOG.exists() else 0
检查("再跑一局是追加", 后 > 前, f"{前} -> {后}")
print(f"\n{ok}/{总} 项通过")