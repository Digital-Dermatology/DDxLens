# Dermatology terminology mapping

DDxLens assigns a shared **concept ID** to equivalent skin condition labels so
that analyses can count the same condition consistently across datasets.

This release maps **3,250 source labels** to **940 concepts** across SCIN,
Derm-DDx, and the labelled collections in SkinMap.

## How labels match

Derm1M uses `hives` where SCIN uses `Urticaria`. Both labels share a concept ID.
The mapping also preserves differences in specificity, as the two eczema
examples show.

| Source | Original label | Preferred name | Concept ID |
| --- | --- | --- | --- |
| Derm1M (SkinMap) | hives | Urticaria | `DDX:C000547` |
| SCIN | Urticaria | Urticaria | `DDX:C000547` |
| SCIN | Eczema | Eczema, unspecified | `DDX:C000365` |
| PASSION (SkinMap) | atopic eczema | Atopic dermatitis | `DDX:C000117` |

## Look up a label in Python

Run this example from the repository root. Copy the exact `source` and
`raw_term` values from [the mapping table](source_term_mapping.csv), including
capitalization.

```python
from external_mapping.mapping import Mapping

mapping = Mapping()
record = mapping.lookup("SkinMap:Derm1M", "hives")

if record is not None:
    print(record["preferred_label"], record["matching_concept_id"])
    # Urticaria DDX:C000547
```

- **Compare labels** using `matching_concept_id`. By default, it equals the
  original `concept_id`. The optional `accepted_icd_code` may be blank even
  when a label has a concept ID.
- **Handle missing labels** by checking for `None`. The lookup is case-sensitive
  and does not guess a match. When mapping a list, `map_annotations()` keeps
  unmatched entries in their original positions as `None`.

## Files

| File | Contents |
| --- | --- |
| [source_term_mapping.csv](source_term_mapping.csv) | Original labels, concept IDs, ICD codes, review status, and evidence links |
| [mapping.py](mapping.py) | Python functions for looking up individual labels and lists |
| [source_lookups.json](source_lookups.json) | Mapping records indexed by source and original label |
| [release.json](release.json) | Release version, counts by source, omissions, and checksums |
| [Third-party notices](THIRD_PARTY_NOTICES.md) and [SCIN license](SCIN-LICENSE.txt) | Source attribution and terms of use |

## Release scope

The 11 December 2026 export preserves the concept IDs, accepted ICD codes,
mapping statuses, and disease-component links from the internal mapping.
No new clinical mapping decisions were made during cleanup. The mappings
have not undergone clinical validation.

This package contains terminology mappings only. It excludes images, patient
annotations, differential diagnosis lists, and textbook mappings. Textbook
analyses require the separate private mapping.

The export also omits unresolved labels and captions, administrative entries,
legacy compatibility files, occurrence counts, and official ICD descriptions.
