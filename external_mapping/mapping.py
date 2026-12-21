"""Exact source-label lookup for the cleaned terminology mapping.

Use concept IDs for matching. Unlisted terms return None and are never fuzzy
matched. The optional disease-component projection is explicit.
"""
from __future__ import annotations

import json
from pathlib import Path


class Mapping:
    def __init__(self, directory=None):
        self.directory = Path(directory) if directory else Path(__file__).resolve().parent
        payload = json.loads((self.directory / "source_lookups.json").read_text(encoding="utf-8"))
        self.release = payload["release"]
        self.sources = payload["sources"]
        self.book_entries = None

    def lookup(self, source, raw_term, *, disease_component=False):
        """Return a copied mapping record, or None for an unlisted term."""
        if source.startswith("book_") and source not in self.sources:
            raise FileNotFoundError(
                "Book mappings are not included. Use Mapping(directory=...) with "
                "your separately obtained complete private mapping for book analyses."
            )
        value = self.sources.get(source, {}).get(raw_term)
        if value is None:
            return None
        value = dict(value)
        if disease_component and value["disease_component_concept_id"]:
            value["matching_concept_id"] = value["disease_component_concept_id"]
            value["matching_role"] = "explicit_disease_component_projection"
        else:
            value["matching_concept_id"] = value["concept_id"]
            value["matching_role"] = "preserved_source_concept"
        return value

    def book_entry(self, index):
        """Read private entry mappings only when explicitly requested."""
        if self.book_entries is None:
            path = self.directory / "book_entry_mapping.json"
            if not path.is_file():
                raise FileNotFoundError(
                    "Book entry mappings are not distributed in this package. "
                    "Use Mapping(directory=...) with your complete private mapping."
                )
            self.book_entries = json.loads(path.read_text(encoding="utf-8"))
        return dict(self.book_entries[index])

    def map_annotations(self, source, raw_terms, *, disease_component=False):
        """Preserve input order and length; unlisted annotations produce None."""
        return [self.lookup(source, raw, disease_component=disease_component) for raw in raw_terms]
