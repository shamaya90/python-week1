"""D10 · game.py —— 一局的流程 + 把过程记进日志。

D9 的基础上加三件事：
  TODO 1：取一个 logger
  TODO 2：只在入口保护里配置一次 logging（写 game.log）
  TODO 4：在猜大/猜小和结束时各记一条
"""

import logging
import random

import ui
import storage

# TODO 1：取一个日志器，名字用 "game"。
#   写法：
#       logger = logging.getLogger("game")
logger = logging.getLogger("game")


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
            logger.debug("猜了 %d，大了", n)
            # TODO 4a：记一条 debug，说明猜大了
            #   写法：logger.debug("猜了 %d，大了", n)
        else:
            ui.说("小了")
            logger.debug("猜了 %d，小了", n)
            # TODO 4b：记一条 debug，说明猜小了
    ui.说(f"你猜了{次数}次")
    logger.info("猜中，用了 %d 次", 次数)
    # TODO 4c：记一条 info，说明这局中了，用了几次
    #   写法：logger.info("猜中，用了 %d 次", 次数)
    storage.save_score(次数)

if __name__ == "__main__":
    logging.basicConfig(
        filename="game.log",
        level=logging.DEBUG,
        encoding="utf-8",
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    play()


# TODO 2：入口保护里**先配置日志，再开玩**。
#   配置只需要在「程序入口」做一次，所以放在这个 if 里面：
#
#       if __name__ == "__main__":
#           logging.basicConfig(
#               filename="game.log",
#               level=logging.DEBUG,
#               encoding="utf-8",
#               format="%(asctime)s %(levelname)s %(name)s %(message)s",
#           )
#           play()
#
#   四个参数各管一件事：
#     filename  写到哪个文件（不写就打到屏幕）
#     level     低于这个级别的日志丢掉；DEBUG 是最低的
#     encoding  不加会按系统编码写，中文在别的机器上会乱码
#     format    每行长什么样：%(asctime)s 时间、%(levelname)s 级别、
#               %(name)s 日志器名、%(message)s 正文
