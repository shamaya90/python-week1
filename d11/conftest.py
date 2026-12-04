"""pytest 的公共夹具（fixture）放这里，pytest 会自动加载，不用 import。

为什么要有它：storage.py 里 CSV 指向真实的 scores.csv，
测试要是直接跑，就会往你的真实成绩表里插假数据。
这个夹具每次测试都给一个临时文件，测完自己删。
"""
import pytest

import storage


@pytest.fixture
def 临时分(tmp_path, monkeypatch):
    """把 storage.CSV 临时指到 pytest 给的临时目录，测完不影响真实文件。"""
    p = tmp_path / "scores.csv"
    monkeypatch.setattr(storage, "CSV", p)
    return p
