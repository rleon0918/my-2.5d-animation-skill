"""Check basic local tools without installing or changing anything."""

from __future__ import annotations

import platform
import shutil
import sys


def main() -> None:
    print("2.5D Animation Skill — environment check")
    print(f"Operating system: {platform.system()} ({platform.release()})")
    print(f"Python: {sys.version.split()[0]}")

    for command in ("blender", "ffmpeg"):
        location = shutil.which(command)
        status = location if location else "not found"
        print(f"{command}: {status}")

    print("\nThis check only reads the environment; it does not install or modify software.")


if __name__ == "__main__":
    main()
