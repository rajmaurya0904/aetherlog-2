"""Allow running the package as ``python -m aetherlog``."""

import sys

from aetherlog.cli import main

if __name__ == "__main__":
    sys.exit(main())
