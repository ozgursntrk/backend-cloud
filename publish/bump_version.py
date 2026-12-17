"""Write the new version into the VERSION file.

semantic-release runs this script in its "prepare" step (see release.config.js):

    python publish/bump_version.py 1.2.3
"""

import re
import sys
from pathlib import Path

VERSION_FILE = Path(__file__).resolve().parent.parent / "VERSION"
SEMVER = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: python publish/bump_version.py <version>")

    version = sys.argv[1].strip().removeprefix("v")
    if not SEMVER.match(version):
        sys.exit(f"not a semantic version: {version!r}")

    old = VERSION_FILE.read_text(encoding="utf-8").strip() if VERSION_FILE.exists() else "none"
    VERSION_FILE.write_text(version + "\n", encoding="utf-8")
    print(f"VERSION: {old} -> {version}")


if __name__ == "__main__":
    main()
