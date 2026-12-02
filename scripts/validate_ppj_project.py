"""Compatibility wrapper: python scripts/validate_ppj_project.py --project <code> [--json|--quiet]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ppe.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(["validate", *sys.argv[1:]]))
