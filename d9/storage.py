"""D9 · storage.py —— 只管「存取分数」，不碰输入输出。

从 D8 原样搬过来的，这次只做两件事：
  1) 删掉 return 后面那段跑不到的死代码（TODO 0）
  2) 在文件末尾加入口保护（TODO 1）
"""

from datetime import datetime
from pathlib import Path
import csv

BASE = Path(__file__).parent
CSV = BASE / "scores.csv"


def save_score(次数):
    """往 CSV 追加一行：时间, 次数。文件不存在就先写表头。"""
    if not CSV.exists():
        with open(CSV, "w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerow(["time", "times"])
    with open(CSV, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow([datetime.now(), 次数])


def show_stats():
    """算出「共 N 局，平均 X 次」，返回字符串，不自己 print。"""
    with open(CSV, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        nums = []
        for row in reader:
            nums.append(int(row[1]))
    if not nums:
        return "还没有记录"       
    return f"共{len(nums)}局,平均{sum(nums)/len(nums):.1f}次猜中"

if __name__ == "__main__":
    print(show_stats())
# TODO 1：在文件末尾加入口保护，让它「直接运行」时打印当前统计，
#         被别的文件 import 时什么都不做。
#   写法：
#       if __name__ == "__main__":
#           print(show_stats())
