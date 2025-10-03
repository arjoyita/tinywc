from tinywc.cli import count_file
from pathlib import Path

def test_count_file(tmp_path: Path):
    p = tmp_path / "sample.txt"
    p.write_text("hello world\nthis is tinywc\nlast line")
    lines, words, bytes_ = count_file(str(p))
    assert lines == 3
    assert words == 7
    assert bytes_ > 0
