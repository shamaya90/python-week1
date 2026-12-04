"""D9 · game.py —— 只管「一局的流程」，不碰文件、不碰 input。

这次只加一件事：入口保护（TODO 1）。
"""

import random

import ui
import storage


def play():
    """玩一局：随机出题 → 反复问 → 猜中收尾 → 存分。"""
    次数 = 0
    P = random.randint(1, 100)
    while True:
        次数 = 次数 + 1
        n = ui.问数字()
        if n == P:
            ui.说("猜对了")
            break
        elif n > P:
            ui.说("大了")
        else:
            ui.说("小了")
    ui.说(f"你猜了{次数}次")
    storage.save_score(次数)

if __name__ == "__main__":
    play()

# TODO 1：加入口保护，「直接运行 game.py」时开始玩一局。
#   写法：
#       if __name__ == "__main__":
#           play()
#   为什么要它：现在你在自测里 import game，如果 play() 写在顶层，
#   一导入就开始要输入，别人根本没法用你的模块。
