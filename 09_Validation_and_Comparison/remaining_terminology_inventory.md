# Remaining terminology inventory

Fresh scan of all CSV files, including historical audit CSVs. Counts are matching cells (a cell matching multiple terms counts once); headers are reported separately. Search is case-insensitive and uses word stems and phrases, excluding unrelated inventory and resamples matches. Display status refers to create_review_view.py: ordinary columns are included, provenance is suppressed and recorded in the manifest; audit files are excluded. Source CSVs retain every field.

CSV files scanned: 39.

| Full path | Column | Matching cells | Example values | Review export display |
|---|---|---:|---|---|
| [presentation_manual_review.csv](<C:/Users/kzada/Desktop/Software Engineering/Projects/MIRAI_Reference_Data/09_Validation_and_Comparison/presentation_manual_review.csv>) | `example` | 9 | `invented detail`; `first 40 reconstructed responses`; `Source classification; reconstructed rows are synthetic` | No: historical audit |
| [terminology_inventory.csv](<C:/Users/kzada/Desktop/Software Engineering/Projects/MIRAI_Reference_Data/09_Validation_and_Comparison/terminology_inventory.csv>) | `matched_terms` | 129977 | `reconstructed`; `illustrative; reconstructed; synthetic`; `reconstructed; reference` | No: historical audit |
| [terminology_inventory.csv](<C:/Users/kzada/Desktop/Software Engineering/Projects/MIRAI_Reference_Data/09_Validation_and_Comparison/terminology_inventory.csv>) | `excerpt` | 117003 | `AUD-036,0,1,"Value missing or differs from expected evidence; Rule language: passes on the quoted response, using deterministic rule.",reconstructed_reference`; `AUD-037,0,0,"Value missing or differs from expected evidence; Rule length: fails on the quoted response, using deterministic rule.",reconstructed_reference`; `AUD-038,0,0,"Value missing or differs from expected evidence; Rule formality: fails on the quoted response, using deterministic rule.",reconstructed_reference` | No: historical audit |

CSV files containing matches: 2.

Historical audit examples are preserved as records of the earlier review and may quote obsolete identifiers or wording. Provenance fields preserve source classifications; the review export suppresses those columns and records their classifications and counts in its manifest. Identifiers retain historical values only in the audit material.
