"""D11 · 给 storage.py 写测试：python -m pytest -q"""
import pytest

import storage

def test_save_score_写一行(临时分):
    """存一局之后，CSV 多一行，show_stats 算得对。"""
    storage.save_score(3)
    行 = 临时分.read_text(encoding="utf-8").splitlines()
    assert len(行) == 2, f"应该是表头+1行，实际 {行}"
    assert storage.show_stats()== "共1局,平均3.0次猜中"

def test_show_stats_空文件(临时分):
    """只有表头时，不能崩，要返回「还没有记录」。"""
    临时分.write_text("time,times\n", encoding="utf-8")
    assert storage.show_stats() == "还没有记录"

def test_show_stats_坏行(临时分):
    """times 那列不是数字时，应当抛 ValueError（现在的行为就是这样）。"""
    临时分.write_text("time,times\n2026-01-01,abc\n", encoding="utf-8")
    with pytest.raises(ValueError):
      storage.show_stats()