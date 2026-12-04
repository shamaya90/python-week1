"""D8 · game.py —— 只管「一局的流程」，不碰文件、不碰 input。

流程要用的东西都从 storage / ui 拿。
"""

import random

import ui
import storage


def play():
    """玩一局：随机出题 → 反复问 → 猜中收尾 → 存分。"""
    次数 = 0
    P = random.randint(1,100)
    while True:
        次数 = 次数 + 1
        n = ui.问数字()
        if n == P:
            ui.说("猜对了")
            break
        elif n > P:
            ui.说("大了")
        else :
            ui.说("小了")
    ui.说(f"你猜了{次数}次")
    storage.save_score(次数)
    # TODO 5：写循环
    #   1) 次数 + 1
    #   2) n = ui.问数字()
    #   3) 猜中 → ui.说("猜对了") 并 break
    #   4) 大了/小了 → 用 ui.说(...)
    # 循环外：ui.说(f"你猜了{次数}次")，然后 storage.save_score(次数)
