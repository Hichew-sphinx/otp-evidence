"""Run leave-one-observation-out sensitivity analysis, excluding singleton groups."""
from collections import Counter
from review import read_csv, ROOT, classify


def grades(rows):
    return {p: grade for p, grade, _ in classify(rows)}


def main():
    rows = read_csv(ROOT / "data/observations.csv")
    base = grades(rows)
    sizes = Counter(r["p"] for r in rows)
    changed = total = 0
    for r in rows:
        if sizes[r["p"]] == 1:
            continue
        total += 1
        new = grades([x for x in rows if x["id"] != r["id"]])
        changes = [f"{p}:{base[p]}->{new[p]}" for p in base if base[p] != new[p]]
        changed += bool(changes)
        print(r["id"], " ".join(changes) or "unchanged")
    print(f"eligible={total} changed={changed} unchanged={total - changed}")


if __name__ == "__main__":
    main()
