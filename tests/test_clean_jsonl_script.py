from pathlib import Path

from clean_jsonl import main

from retrievallab.ingest.clean_text import read_jsonl, write_jsonl

SAMPLE = Path(__file__).parent / "fixtures" / "sample.jsonl"


def test_cleans_every_row(tmp_path):
    output = tmp_path / "clean.jsonl"
    assert main([str(SAMPLE), str(output)]) == 0
    rows = read_jsonl(output)
    assert [row["id"] for row in rows] == ["s1", "s2", "s3", "s4", "s5"]
    assert rows[0]["text"] == "how to handle missing values in pandas?"
    assert rows[4]["text"] == "merge vs join kya difference hai"


def test_wrong_arguments_return_2(capsys):
    assert main([]) == 2
    assert "Usage" in capsys.readouterr().err


def test_row_without_text_returns_1_and_writes_nothing(tmp_path):
    bad = tmp_path / "bad.jsonl"
    output = tmp_path / "clean.jsonl"
    write_jsonl([{"id": "x"}], bad)
    assert main([str(bad), str(output)]) == 1
    assert not output.exists()