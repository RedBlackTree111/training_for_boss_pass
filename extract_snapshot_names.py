import re
from pathlib import Path

src = Path(r"C:\Users\Admin\.cursor\browser-logs\snapshot-2026-04-28T16-46-35-462Z-nqd5r8.log")
dst = Path(r"c:\ОЛЬГА документы\2 JAVA\подготовка к боссу\extracted_names.txt")

text = src.read_text(encoding="utf-8")
vals = [m.group(1).strip() for m in re.finditer(r"^\s*name:\s*(.+)$", text, flags=re.M)]
clean = []
for v in vals:
    if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
        v = v[1:-1]
    if not clean or clean[-1] != v:
        clean.append(v)

dst.write_text("\n".join(clean), encoding="utf-8")
print(f"written {len(clean)} lines to {dst}")
