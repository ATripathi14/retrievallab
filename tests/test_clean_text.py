from retrievallab.ingest.clean_text import normalize, read_jsonl, write_jsonl


def test_normalize_lowercases():
    assert normalize("Pandas DataFrame") == "pandas dataframe"


def test_normalize_trims_and_collapses_spaces():
    assert normalize("  pandas    me \t missing\n values  ") == "pandas me missing values"


def test_normalize_empty_string():
    assert normalize("   ") == ""


def test_jsonl_round_trip(tmp_path):
    rows = [
        {"id": "a1", "text": "pandas me missing values kaise handle kare"},
        {"id": "a2", "text": "नमस्ते, pandas"},
    ]
    path = tmp_path / "rows.jsonl"
    write_jsonl(rows, path)
    assert read_jsonl(path) == rows


def test_read_jsonl_skips_blank_lines(tmp_path):
    path = tmp_path / "rows.jsonl"
    path.write_text('{"id": 1}\n\n{"id": 2}\n', encoding="utf-8")
    assert read_jsonl(path) == [{"id": 1}, {"id": 2}]