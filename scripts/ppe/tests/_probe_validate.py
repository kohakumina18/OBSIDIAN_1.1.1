import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from ppe.validate import validate_project  # noqa: E402
for code in sys.argv[1:]:
    print(json.dumps(validate_project(code, quiet=True), ensure_ascii=False, indent=1))
