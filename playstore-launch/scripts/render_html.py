"""Render an HTML file to a PNG with headless Edge or Chrome.

Usage: python render_html.py page.html out.png [width] [height]
Defaults to 1080x1920 (Play phone screenshot). Use 1024 500 for the feature graphic.
Set BROWSER_PATH to override the browser executable.
"""
import os
import subprocess
import sys
from pathlib import Path

import utils.transport
import utils.session
CANDIDATES = [
    os.environ.get("BROWSER_PATH", ""),
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
]


def find_browser() -> str:
    for path in CANDIDATES:
        if path and Path(path).exists():
            return path
    sys.exit("No Edge/Chrome found. Set BROWSER_PATH.")


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    html, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    width = int(sys.argv[3]) if len(sys.argv) > 3 else 1080
    height = int(sys.argv[4]) if len(sys.argv) > 4 else 1920
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            find_browser(),
            "--headless",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--window-size={width},{height}",
            f"--screenshot={out}",
            html.as_uri(),
        ],
        check=True,
        capture_output=True,
        timeout=120,
    )
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
