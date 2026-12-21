from pathlib import Path
import json
import csv

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
DATA.mkdir(exist_ok=True)            # 没有就建，已有也不报错

scores = [
    {"name": "张三", "score": 90},
    {"name": "李四", "score": 78},
    {"name": "王五", "score": 85},
]

p = DATA / "scores.json"
p.write_text(json.dumps(scores, ensure_ascii=False, indent=2), encoding="utf-8")

print("文件写好了:", p.exists(), p.stat().st_size, "字节")
print(p.read_text(encoding="utf-8"))

loaded = json.loads(p.read_text(encoding="utf-8"))
print("读回来:", loaded)
print("平均分:", sum(x["score"] for x in loaded) / len(loaded))

csv_path = DATA / "students.csv"
with open(csv_path, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "score"])
    for x in scores:
        w.writerow([x["name"], x["score"]])

with open(csv_path, encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], row["score"])