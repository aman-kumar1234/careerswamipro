import csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "prototype"))
from assistant import answer_v1
with (ROOT / "checkpoints/worksheet-02.csv").open(encoding="utf-8-sig") as f:
    cases = list(csv.DictReader(f))
for c in cases:
    print("="*72)
    print(c["Case ID"], c["Question"])
    print(answer_v1(c["Question"]))
print(f"\nExecuted {len(cases)} cases using deterministic local Python prototype v1.0.")
