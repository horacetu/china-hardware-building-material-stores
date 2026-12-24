"""给五金、水暖、涂料企业排省份优先级，再看厨卫店相对集中的省份。只用 Python 标准库。"""
import csv

def load(name):
    with open(f"data/{name}", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

provinces = load("provinces.csv")
total = sum(int(r["建材五金"]) for r in provinces)
provinces.sort(key=lambda r: int(r["建材五金"]), reverse=True)
print("建材五金店按省份累计覆盖")
covered = 0
for i, r in enumerate(provinces, 1):
    covered += int(r["建材五金"])
    if i in (3, 5, 10, 15):
        print(f"前 {i} 个省份  {covered / total:.1%}")

provinces.sort(key=lambda r: int(r["厨卫"]) / int(r["建材五金"]), reverse=True)
print("\n每 100 家建材五金店对应的厨卫店，最多的 5 个省份")
for r in provinces[:5]:
    print(f'{r["省份"]}  {int(r["厨卫"]) / int(r["建材五金"]) * 100:.0f} 家')
