"""D8 自测：跑  python 自测.py

验四件事：
1) 三个文件都能单独 import（storage/ui 不会一 import 就干活）
2) storage.save_score 能往 CSV 追加，show_stats 能算出文字
3) game.play 用模拟输入能跑完一局（答案固定 50，猜 60→40→50）
4) game.py 里没有 input()/print()（"只管流程"这条守住了）
"""
import io
import sys
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

这里 = Path(__file__).parent
sys.path.insert(0, str(这里))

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


try:
    import storage
    import ui
    import game
except Exception as e:
    print(f"[还没开始] import 失败：{type(e).__name__}: {e}")
    sys.exit(1)

# 1. 模块能被 import，且没副作用
检查("storage 可导入", hasattr(storage, "save_score") and hasattr(storage, "show_stats"))
检查("ui 可导入", hasattr(ui, "问数字") and hasattr(ui, "说"))
检查("game 可导入", hasattr(game, "play"))

# 2. storage 单独能用
csv_path = 这里 / "scores.csv"
if csv_path.exists():
    csv_path.unlink()
try:
    行数0 = len(csv_path.read_text(encoding="utf-8").splitlines()) if csv_path.exists() else 0
    storage.save_score(3)
    检查("save_score 建文件并写一行", csv_path.exists() and len(csv_path.read_text(encoding="utf-8").splitlines()) == 2,
         csv_path.read_text(encoding="utf-8") if csv_path.exists() else "没建文件")
    统计 = storage.show_stats()
    检查("show_stats 返回文字", isinstance(统计, str) and "1" in 统计, 统计)
except Exception as e:
    检查("storage 能用", False, f"{type(e).__name__}: {e}")

# 3. game.play 用模拟输入跑一局
try:
    before = len(csv_path.read_text(encoding="utf-8").splitlines()) if csv_path.exists() else 0
    buf = io.StringIO()
    with patch("random.randint", return_value=50),          patch("builtins.input", side_effect=["60", "40", "50"]),          redirect_stdout(buf):
        game.play()
    out = buf.getvalue()
    after = len(csv_path.read_text(encoding="utf-8").splitlines()) if csv_path.exists() else 0
    检查("play 跑完并提示", "猜对了" in out and "你猜了3次" in out, out.strip()[:80])
    检查("play 存了分", after == before + 1, f"{before}->{after}")
except Exception as e:
    检查("play 能跑通", False, f"{type(e).__name__}: {e}")

# 4. game.py 不该有 input/print
源码 = (这里 / "game.py").read_text(encoding="utf-8")
检查("game.py 没有 input()", "input(" not in 源码)
检查("game.py 没有 print(", "print(" not in 源码)

print(f"\n{ok}/{总} 项通过")
