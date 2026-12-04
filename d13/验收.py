"""D13 验收：python 验收.py

重构的验收标准（四条）：
1) 功能没变——原有 pytest 用例全绿
2) 每个函数不超过 20 行（play 现在 24 行）
3) 三个文件总行数 ≤ 115（现在是 141：game 73 + storage 49 + ui 19）
4) 魔法数 100 提成常量：不能再出现 randint(1, 100) 这种字面量

先跑一遍看清起点，再动手改。
"""
import ast
import re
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


# 1. pytest 全绿
p = subprocess.run([PY, "-m", "pytest", "-q"], cwd=str(这里), capture_output=True,
                   text=True, encoding="utf-8", errors="replace", timeout=120)
检查("pytest 用例全绿（功能没变）", p.returncode == 0, (p.stdout or "").strip().splitlines()[-1] if p.stdout else p.stderr[:120])

# 2. 每个函数 ≤ 20 行
超长 = []
for 名 in ["game.py", "storage.py", "ui.py"]:
    树 = ast.parse((这里 / 名).read_text(encoding="utf-8"))
    for 节点 in ast.walk(树):
        if isinstance(节点, (ast.FunctionDef, ast.AsyncFunctionDef)):
            长度 = 节点.end_lineno - 节点.lineno + 1
            if 长度 > 20:
                超长.append(f"{名}:{节点.name}={长度}")
检查("所有函数 ≤ 20 行", not 超长, "; ".join(超长))

# 3. 总行数
总数 = 0
明细 = []
for 名 in ["game.py", "storage.py", "ui.py"]:
    n = len((这里 / 名).read_text(encoding="utf-8").splitlines())
    总数 += n
    明细.append(f"{名}={n}")
检查("三个文件总行数 ≤ 115", 总数 <= 115, f"{' '.join(明细)} 合计 {总数}")

# 4. 魔法数提成常量（用 AST 判断，中文常量名也认）
源码 = (这里 / "game.py").read_text(encoding="utf-8")
树 = ast.parse(源码)
常量名 = None
for 节点 in 树.body:
    if isinstance(节点, ast.Assign) and len(节点.targets) == 1 and isinstance(节点.targets[0], ast.Name):
        if isinstance(节点.value, ast.Constant) and 节点.value.value == 100:
            常量名 = 节点.targets[0].id
            break
裸用 = re.search(r"randint\(\s*1\s*,\s*100\s*\)", 源码) is not None
检查("100 提成常量、不再裸用", 常量名 is not None and not 裸用, f"常量={常量名} 裸用={裸用}")
print(f"\n{ok}/{总} 项通过")