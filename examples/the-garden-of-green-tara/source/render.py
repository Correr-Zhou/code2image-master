"""Generate geometry and paint the fabric surface from the stored parameters."""

from pathlib import Path
import sys, subprocess

sys.dont_write_bytecode = True
from paint import build, ROOT

(ROOT / "painting.svg").write_text(build())
target = (
    Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path("rendered.png").resolve()
)
subprocess.run(["node", str(ROOT / "render.cjs"), str(target)], check=True)
