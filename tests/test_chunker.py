from dataclasses import asdict

from retrievallab.ingest.chunker import Chunk, make_chunks


def test_make_chunks_assigns_ids_in_order():
    chunks = make_chunks(
        ["first", "second"],
        doc_id="pandas-missing",
        source_url="https://example.com/a.md",
        license="MIT",
    )
    assert [c.id for c in chunks] == ["pandas-missing:0", "pandas-missing:1"]
    assert [c.text for c in chunks] == ["first", "second"]


def test_make_chunks_empty_list():
    assert make_chunks([], doc_id="d", source_url="u", license="MIT") == []


def test_chunk_converts_to_dict():
    chunk = Chunk(id="d:0", doc_id="d", text="hello", source_url="u", license="MIT")
    assert asdict(chunk) == {
        "id": "d:0",
        "doc_id": "d",
        "text": "hello",
        "source_url": "u",
        "license": "MIT",
    }