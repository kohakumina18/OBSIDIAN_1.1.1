"""PPJ Project Provisioning Engine V2.0 - unified entry point.

    python scripts/ppj_engine.py status
    python scripts/ppj_engine.py query --alias Avery
    python scripts/ppj_engine.py context --project <code> --purpose status_update --level L1
    python scripts/ppj_engine.py onboard --manifest project.yaml --prepare | --dry-run | --apply
    python scripts/ppj_engine.py update --event update.yaml --dry-run | --apply
    python scripts/ppj_engine.py validate --project <code>
See 06_AI_Automation/PPE/PPE_QUICK_START.md.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ppe.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
