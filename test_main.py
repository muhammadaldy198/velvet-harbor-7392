import pathlib
import subprocess
import sys

import main

ENTRY = pathlib.Path("/output/entry.txt")


def read_entry():
    return ENTRY.read_text(encoding="utf-8")


def test_entry_is_two_sentences_within_gate():
    text = read_entry()
    assert 1 <= len(text) <= 280
    assert text.strip()
    assert text.count(".") == 2
    assert text == main.ENTRY_TEXT


def test_entry_is_deterministic():
    first = read_entry()
    subprocess.run([sys.executable, "main.py"], check=True)
    assert read_entry() == first
