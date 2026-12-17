from pathlib import Path

from main import ENTRY


def test_character_limit():
    assert 1 <= len(ENTRY) <= 200


def test_word_limit_one_sentence():
    assert len(ENTRY.split()) <= 25
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1
    assert "!" not in ENTRY and "?" not in ENTRY


def test_single_line_and_file_newline(tmp_path):
    assert "\n" not in ENTRY
    target = tmp_path / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    content = target.read_text(encoding="utf-8")
    assert content == ENTRY + "\n"
    assert content.count("\n") == 1
