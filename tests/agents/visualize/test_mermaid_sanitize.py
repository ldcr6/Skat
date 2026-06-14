"""Tests for Mermaid mindmap label sanitization."""

from skat.agents.visualize.utils import sanitize_mermaid_code

DERIVATIVE_MINDMAP = """mindmap
  root((导数))
    定义
      极限定义
        Δy/Δx 的极限
        f'(x) = lim(h->0) [f(x+h)-f(x)]/h
      几何意义
        切线斜率
      物理意义
        瞬时速度
    计算
      求导法则
        链式法则(复合函数求导)
"""


def test_sanitize_mindmap_replaces_brackets_and_arrows():
    out = sanitize_mermaid_code(DERIVATIVE_MINDMAP)
    assert "[f(x+h)" not in out
    assert "->" not in out
    assert "f'(x)" not in out
    assert "【f（x+h）-f（x）】/h" in out
    assert "lim（h→0）" in out
    assert "f′（x）" in out


def test_sanitize_mindmap_preserves_root_and_header():
    out = sanitize_mermaid_code(DERIVATIVE_MINDMAP)
    assert out.startswith("mindmap")
    assert "root((导数))" in out


def test_sanitize_non_mindmap_unchanged():
    flow = "graph TD\n  A --> B"
    assert sanitize_mermaid_code(flow) == flow


def test_sanitize_mindmap_parentheses_on_non_root_lines():
    out = sanitize_mermaid_code(DERIVATIVE_MINDMAP)
    assert "链式法则（复合函数求导）" in out
