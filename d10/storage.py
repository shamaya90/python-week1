"""D10 · storage.py —— 只管「存取分数」+ 记一条日志。

和 D9 比只加了一件事：写分数时顺手记一行 debug 日志（TODO 3）。
"""

import csv
import logging
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).parent
CSV = BASE / "scores.csv"

# 取一个日志器，名字写 "storage"，以后日志里能看出是谁记的。
# 注意这里只「取」，不配置 —— 配置统一在 game.py 里做一次。
logger = logging.getLogger("storage")


def save_score(次数):
    """往 CSV 追加一行：时间, 次数。文件不存在就先写表头。"""
    if not CSV.exists():
        with open(CSV, "w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerow(["time", "times"])
    with open(CSV, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow([datetime.now(), 次数])
        logger.debug("存了一局：%d 次", 次数)
    # TODO 3：记一条 debug 日志，内容是「存了一局，N 次」
    #   写法：
    #       logger.debug("存了一局：%d 次", 次数)
    #   为什么要 %s / %d 而不是 f-string：logging 是「真要写的时候才格式化」，
    #   级别不够时连字符串都不会拼，省事。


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
