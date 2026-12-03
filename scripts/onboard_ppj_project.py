"""Compatibility wrapper: python scripts/onboard_ppj_project.py --manifest m.yaml --prepare|--dry-run|--apply"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ppe.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(["onboard", *sys.argv[1:]]))
