"""D10 · game.py —— 一局的流程 + 把过程记进日志。"""

import logging
import random

import ui
import storage

logger = logging.getLogger("game")

最大值 = 100

def play():
    """玩一局：随机出题 → 反复问 → 猜中收尾 → 存分。"""
    次数 = 0
    P = random.randint(1, 最大值)
    while True:
        次数 = 次数 + 1
        n = ui.问数字()
        if n == P:
            ui.说("猜对了")
            break
        elif n > P:
            ui.说("大了")
            logger.debug("猜了 %d，大了", n)
        else:
            ui.说("小了")
            logger.debug("猜了 %d，小了", n)
    ui.说(f"你猜了{次数}次")
    logger.info("猜中，用了 %d 次", 次数)
    storage.save_score(次数)

if __name__ == "__main__":
    logging.basicConfig(
        filename="game.log",
        level=logging.DEBUG,
        encoding="utf-8",
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    play()