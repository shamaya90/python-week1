"""D8 · storage.py —— 只管「存取分数」，不碰输入输出。

把 game.py 里的 save_score / show_stats 搬到这里。
规矩：这个文件里不许出现 input() 和 print()（除了 show_stats 里那种"算完返回文本"的，改成 return 字符串）。
"""

from datetime import datetime
from pathlib import Path
import csv
BASE = Path(__file__).parent
CSV = BASE / "scores.csv"


def save_score(次数):
    """往 CSV 追加一行：时间, 次数。文件不存在就先写表头。"""

    if not CSV.exists():
        with open(CSV, "w",encoding="utf-8",newline="")as f:
            csv.writer(f).writerow(["time","times"])
    with open(CSV,"a",encoding="utf-8",newline="")as f:
        w = csv.writer(f)
        w.writerow([datetime.now(),次数])

    # TODO 1：从 game.py 搬过来，路径用上面那个 CSV


def show_stats():
    """算出「共 N 局，平均 X 次」，**返回字符串**，不要自己 print。"""
    with open(CSV ,encoding="utf-8", newline="")as f:
        reader = csv.reader(f)
        next(reader)
        nums=[]
        for row in reader:
            nums.append(int(row[1]))
        return f"共{len(nums)}局,平均{sum(nums)/len(nums):.1f}次猜中"
    try:
        with open(CSV, encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f))
    except FileNotFoundError:
        print("还没有成绩scores2.csv 不存在")
        return None

    except PermissionError:
        print("打不开文件：可能被别的程序占用")
        return None
    
    if len(rows) < 2:
        print("还没有成绩（文件里只有表头）")
        return None
    
    # TODO 2：搬过来，但把 print(...) 改成 return f"..."
    #   空文件/只有表头时返回 "还没有记录"