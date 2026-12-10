from dataclasses import dataclass


@dataclass
class Chunk:
    id: str
    doc_id: str
    text: str
    source_url: str
    license: str


def make_chunks(texts: list[str], doc_id: str, source_url: str, license: str) -> list[Chunk]:
    """Turn a list of strings into Chunk objects with ids like 'doc_id:0', 'doc_id:1'."""
    return [
        Chunk(id=f"{doc_id}:{i}", doc_id=doc_id, text=text, source_url=source_url, license=license)
        for i, text in enumerate(texts)
    ]