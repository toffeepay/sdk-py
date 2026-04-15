import sys
from pathlib import Path

_gen_dir = str(Path(__file__).parent / "_gen")
if _gen_dir not in sys.path:
    sys.path.insert(0, _gen_dir)
