"""Keep bibliographic changes separate from immutable scientific evidence."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_publication_map_retains_frozen_source_bytes():
    data = json.loads((ROOT / "docs/publication_evidence.json").read_text())
    assert data["doi"] == "10.3390/life16122009"
    assert data["single_article_wide_code_commit_certified"] is False
    assert len(data["artifacts"]) == len({r["id"] for r in data["artifacts"]}) == 9
    for row in data["artifacts"]:
        path = ROOT / row["path"]
        assert len(row["commit"]) == 40
        assert path.resolve().is_relative_to(ROOT.resolve())
        raw = path.read_bytes()
        assert len(raw) == row["bytes"]
        assert hashlib.sha256(raw).hexdigest() == row["sha256"]
    refs = [r for r in data["artifacts"] if r["scope"].startswith("EXPLICIT_ARTICLE_REFERENCE")]
    assert len(refs) == 3
    assert {r["commit"] for r in refs} == {"3f072de59413f0bc341726f0266400895eaa0ea4"}


def test_article_and_software_citations_are_separate():
    citation = (ROOT / "CITATION.cff").read_text()
    software, article = citation.split("preferred-citation:", 1)
    assert "version: 0.1.0" in software
    assert "date-released: 2026-06-29" in software
    assert "10.3390/life16122009" not in software
    assert 'doi: "10.3390/life16122009"' in article
    assert "date-published: 2026-11-26" in article
    assert article.count("family-names:") == 7
    readme = (ROOT / "README.md").read_text()
    assert "https://doi.org/10.3390/life16122009" in readme
    assert "docs/publication.md" in readme
