"""Render the isolated Motion Canvas pilot for an explicit dry-run comparison."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT = os.path.join(ROOT, "motion-canvas")


def main():
    if len(sys.argv) != 2:
        print("Usage: python pipeline/motion_canvas_preview.py <output.mp4>", file=sys.stderr)
        return 2
    if not os.path.isfile(os.path.join(PROJECT, "node_modules", "playwright", "package.json")):
        print("Motion Canvas preview dependencies are missing; run npm ci in motion-canvas first.", file=sys.stderr)
        return 2
    output = os.path.abspath(sys.argv[1])
    os.makedirs(os.path.dirname(output), exist_ok=True)
    subprocess.run(["npm", "run", "render", "--", "--output", output], cwd=PROJECT, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
