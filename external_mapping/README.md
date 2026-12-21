# Dermatology terminology mapping

Skin conditions may be referred to by different names across datasets and
resources. To ensure consistency across analyses, disease names are harmonized
by mapping equivalent terms to a shared concept identifier. This prevents
the same condition from being treated as multiple distinct diseases and
enables reliable comparisons across resources.

For example, "hives" and "urticaria" are mapped to the same concept ID
('DDX:C000547'), ensuring that both terms are treated as the same condition
throughout the analyses.

In this version we realesed **3250 source-label mapping covering 940 concepts*** from following
- SCIN
- Derm-DDx
- SkinMap Label collection

The concept IDs, accepted ICD codes, mapping statuses and disease-component links are unchanged from the evaluated internal mapping. No new clinical mapping decisions were made during cleanup.

## File Info
- 

## Files
- source_term_mapping.csv : It contains mappings,codes, review status and evidence links.
- (source_lookups.json, mapping.py): Disease mapping files
- release.json : version, counts, omissions and checksums.
- (THIRD_PARTY_NOTICES.md,SCIN-LICENSE.txt) : source attribution and terms.

Book-specific files, unresolved labels/captions, administrative entries, old compatibility exports, occurrence counts and official ICD descriptions are excluded. The complete internal mapping is preserved separately. This package contains terminology mappings, not differential lists, images or patient annotations.

## Usage

```python
from external_mapping.mapping import Mapping

m = Mapping()
record = m.lookup("SCIN_raw_weighted", "Eczema")
concept_id = (record or {}).get("matching_concept_id")
```

<!-- In the existing notebooks, replace the absolute mapping-folder path with the repository's `mapping/` directory. Keep their existing `from mapping import Mapping` import when that directory is on `sys.path`.

Match through `concept_id`, not a three-character ICD category. `accepted_icd_code` is a classification attribute and can be blank even when the concept is mapped. Broad and compound labels remain distinct. Use `disease_component=True` only when deliberately pooling qualified labels by their disease component, and retain `matching_role`.

An omitted or unseen term returns `None`. Check the result before indexing it, as in the example. `map_annotations` preserves list order and length, with `None` in unmatched positions. No fuzzy matching or splitting of compound labels is performed. Source namespaces with no retained terms remain empty dictionaries.

**Book analyses need the separate complete private mapping:** use `Mapping(directory="path/to/private/mapping")`. Book calls on the cleaned package raise an explicit error. Obtaining the book alone does not recreate the curated entry mapping. The public package therefore supports the non-book analyses but does not by itself reproduce textbook comparisons. Do not upload the private mapping alongside this package.

## Interpretation and sharing

The mapping was reviewed against source terminology and documentary references. **It has not been validated by dermatologists.** `retained_exact_name` means the source meaning was preserved, not that its clinical correctness was established. Eligibility flags and mapping status must remain available when forming analysis populations.

Source material retains its own terms, documented in `THIRD_PARTY_NOTICES.md`. The project still needs to specify a licence for its original code and mapping contributions when publishing. No blanket licence over all source material is granted by this ZIP. --> -->
