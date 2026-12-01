from aoclib.parsing import lines


def test_lines():
    assert lines("a\nb\n") == ["a", "b"]
