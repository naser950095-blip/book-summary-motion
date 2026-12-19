#!/usr/bin/env python3
"""Tool check by real calls (WORKFLOW.md §3.1): one row per tool, ready to paste into the state file.

    python3 tools_check.py                      # every tool
    python3 tools_check.py --stage 02           # only the tools stage 02 needs
    python3 tools_check.py --stage 08 --root ~/bsm

Each check is a real call, never a guess: an MCP server is started and answers initialize and tools/list
through tools/mcp_call.py (MCP, as the series requires); Pillow renders Arabic with libraqm; each font file is
hashed against rules/ARABIC-TYPOGRAPHY.md §2; Remotion, ffmpeg and ffprobe print their versions.
Exit code 0 when every checked tool is available, 1 otherwise: a stage whose tool is missing stops.
Standard library only, Python 3.9+.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONTS = {"Cairo[slnt,wght].ttf": "667c987182391c91f4e57a2f455b1794fb5e3ee6ca4ef3383e86bb690fa9c964",
         "ReadexPro[HEXP,wght].ttf": "268bba7e1e8f3b14d798b3fb0e40ebaa3fc39308c9ac0020e2faf6df181cc30e"}
# Tools each stage needs (the stage cards' "الأدوات المطلوبة"). Drive is checked by the executor's own connector.
STAGES = {
    "00": ["python"], "01": ["python"],
    "02": ["pillow", "fonts", "vectorcraft"], "03": ["pillow", "fonts", "vectorcraft"],
    "04": ["pillow"], "05": ["remotion", "ffmpeg", "pillow"],
    "06": ["vectorcraft", "anicraft", "node"], "07": ["pillow", "fonts", "remotion"],
    "08": ["effectcraft"], "09": ["ffmpeg"], "10": ["remotion", "ffmpeg", "effectcraft"], "11": [],
}
ORDER = ["python", "pillow", "fonts", "vectorcraft", "anicraft", "effectcraft", "remotion", "node", "ffmpeg"]


def run(argv: list[str], timeout: int = 120, cwd: Path | None = None) -> tuple[bool, str]:
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=cwd)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return False, str(exc).splitlines()[0][:160]
    out = (p.stdout.strip() or p.stderr.strip()).splitlines()
    return p.returncode == 0, (out[0] if out else f"exit {p.returncode}")[:200]


def check(tool: str, root: Path) -> tuple[str, bool, str]:
    t = root / "tools"
    if tool == "python":
        return f"{sys.executable} --version", sys.version_info >= (3, 9), sys.version.split()[0]
    if tool == "pillow":
        py = t / "venv" / "bin" / "python"
        code = ("from PIL import Image, ImageDraw, ImageFont, features, __version__ as v;"
                "ok=features.check('raqm');print(v, 'raqm', features.version('raqm') if ok else 'MISSING');"
                "raise SystemExit(0 if ok else 1)")
        ok, out = run([str(py if py.exists() else sys.executable), "-c", code])
        return "Pillow + features.check('raqm')", ok, out
    if tool == "fonts":
        bad = []
        for name, sha in FONTS.items():
            f = t / "fonts" / name
            if not f.exists() or hashlib.sha256(f.read_bytes()).hexdigest() != sha:
                bad.append(name)
        return "sha256 of the two fonts", not bad, "both match" if not bad else "missing or different: " + ", ".join(bad)
    if tool in ("vectorcraft", "anicraft", "effectcraft"):
        cli = t / "bin" / f"{tool}-cli"
        cli = str(cli) if cli.exists() else (shutil.which(f"{tool}-cli") or str(cli))
        rd, wr = t / "check" / tool / "read", t / "check" / tool / "write"
        rd.mkdir(parents=True, exist_ok=True)
        wr.mkdir(parents=True, exist_ok=True)
        server = {"vectorcraft": f"{cli} mcp --headless --automation-read-root {rd} --automation-write-root {wr}",
                  "anicraft": f"{cli} mcp --automation-read-root {rd} --automation-write-root {wr}",
                  "effectcraft": f"{cli} mcp"}[tool]
        ok, out = run([sys.executable, str(HERE / "mcp_call.py"), "check", "--server", server], timeout=180)
        return f"MCP initialize + tools/list: {tool}-cli mcp", ok, out
    if tool == "remotion":
        d = t / "remotion"
        ok, out = run(["npx", "--no-install", "remotion", "--version"], cwd=d if d.exists() else None)
        return "npx remotion --version", ok, out
    if tool == "node":
        ok, out = run(["node", "--version"])
        if ok and out.lstrip("v").split(".")[0].isdigit() and int(out.lstrip("v").split(".")[0]) < 18:
            return "node --version", False, out + " (needs 18 or newer)"
        return "node --version", ok, out
    if tool == "ffmpeg":
        ok1, out1 = run(["ffmpeg", "-version"])
        ok2, out2 = run(["ffprobe", "-version"])
        return "ffmpeg -version, ffprobe -version", ok1 and ok2, f"{out1[:60]} / {out2[:60]}"
    return tool, False, "unknown tool"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=os.environ.get("BSM_ROOT", str(Path.home() / "bsm")))
    ap.add_argument("--stage", choices=sorted(STAGES), help="check only what this stage needs")
    a = ap.parse_args()
    root = Path(a.root).expanduser()
    tools = STAGES[a.stage] if a.stage else ORDER
    stamp = time.strftime("%Y-%m-%d %H:%M")
    print(f"| المرحلة | الأداة | النداء الذي فُحصت به | النتيجة (متاحة / غائبة، والنسخة) | التاريخ والمنفذ |")
    print("|---|---|---|---|---|")
    all_ok = True
    for tool in tools:
        how, ok, out = check(tool, root)
        all_ok &= ok
        print(f"| {a.stage or 'كل المراحل'} | {tool} | `{how}` | {'متاحة' if ok else 'غائبة'}: {out.replace('|', '/')} | {stamp} |")
    if not tools:
        print(f"| {a.stage} | لا أداة محلية | | | {stamp} |")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
