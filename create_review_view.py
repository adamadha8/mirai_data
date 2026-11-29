"""Create a separate, labeled review view from the existing source files."""
from pathlib import Path
import argparse,csv,hashlib,json
root=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--output',required=True,help='new directory outside this package');a=p.parse_args();out=Path(a.output).resolve()
if out.exists():raise SystemExit('Output already exists; choose a new directory.')
if out==root or root in out.parents:raise SystemExit('Choose an output outside the source package.')
out.mkdir(parents=True)
# Historical review artifacts document past findings and are not testing datasets.
audit_files = {'presentation_manual_review.csv', 'terminology_inventory.csv', 'terminology_summary.csv'}
sources = [p.relative_to(root).as_posix() for p in sorted(root.rglob('*.csv'))
           if '.git' not in p.parts and p.name not in audit_files]
manifest=[]
for source in sources:
 path=root/source; dest=out/source;dest.parent.mkdir(parents=True,exist_ok=True)
 with path.open(encoding='utf-8-sig',newline='') as f:
  reader=csv.DictReader(f);fields=reader.fieldnames or [];rows=list(reader)
  # Suppress only per-row provenance when the origin is recorded in the accompanying manifest.
  displayed=[x for x in fields if x!='provenance']
  with dest.open('w',encoding='utf-8',newline='') as g:
   writer=csv.DictWriter(g,fieldnames=displayed,extrasaction='ignore');writer.writeheader();writer.writerows(rows)
 manifest.append(dict(source=source,source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),rows=len(rows),suppressed_columns=[x for x in fields if x not in displayed],provenance_counts={v:sum(1 for row in rows if row.get('provenance') == v) for v in sorted({row.get('provenance', '') for row in rows})} if 'provenance' in fields else {},value_mapping={}))
(out/'REVIEW_CONTEXT.md').write_text('''# Review context\n\nThese files are a presentation view of the MIRAI reference package. Their persona records, responses, evaluator decisions and timings are reference material and do not represent original study records or measurements. The originating source for each file, its hash and any display-only transformations are recorded in manifest.json. Per-row provenance fields remain in the source files. Keep this context with the exported files.\n\nNo counts, identifiers or numerical values are changed. Timing and benchmark notes and analysis assumptions remain visible because they are needed to interpret those records.\n''',encoding='utf-8')
(out/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print('Wrote',len(manifest),'review files and context to',out)
