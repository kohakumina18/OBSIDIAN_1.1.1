"""Manual probe: parse the fixture sources and print coverage (not part of the unittest suite)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from ppe.sow_parser import parse_markdown  # noqa: E402

V = Path(__file__).resolve().parents[3]
for f in sys.argv[1:]:
    r = parse_markdown(V / f)
    c = r["coverage"]
    print(Path(f).name[:40], c["records_by_type"], "dups", c["duplicate_ids"][:6], "unresolved_tables", len(c["unresolved_tables"]))
