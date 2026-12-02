"""Compatibility wrapper: python scripts/query_ppj_project.py --project <code>|--alias <name>|--domain <d> [--artifacts] [--records [type]]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ppe.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(["query", *sys.argv[1:]]))
