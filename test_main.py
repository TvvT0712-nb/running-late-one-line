import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from main import LINE
assert 1 <= len(LINE) <= 200, len(LINE)
assert LINE.strip() == LINE and "\n" not in LINE
assert LINE.endswith(".")
print(f"ok chars={len(LINE)} bytes={len(LINE.encode())} line={LINE}")
