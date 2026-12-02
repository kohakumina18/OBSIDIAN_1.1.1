"""Compatibility wrapper: python scripts/update_ppj_project.py --event e.yaml --dry-run|--apply"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ppe.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(["update", *sys.argv[1:]]))
