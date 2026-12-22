"""Replay manually coded evidence. No APK, account, network, or secrets needed."""
import argparse
import base64
import csv
import hashlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PATTERNS = tuple(f"P{i}" for i in range(1, 13))
# Closed vocabulary for this study. New observation types require a reviewed change.
SCHEMA = {
    "P1": {"api_constant": "sdk"},
    "P2": {"method_definition": "sdk", "address_extra": "other"},
    "P3": {"get_client": "sms", "start_listener": "sms"},
    "P4": {"phone_display": "ui", "request_template": "request"},
    "P5": dict.fromkeys(("sms_action", "sms_status", "sms_text"), "receiver"),
    "P6": {"otp_field": "confirmation", "token_id": "signin"},
    "P7": {"package_name": "other"},
    "P8": {},
    "P9": {"sha256": "preferences cache"},
    "P10": {"base64": "preferences"},
    "P11": {"copy_range": "other"},
    "P12": {"hash_read": "marketing", "hash_write": "marketing"},
}
CANDIDATES = {"api_constant", "get_client", "start_listener", "sms_action",
              "sms_status", "sms_text", "token_id", "package_name", "sha256",
              "base64", "copy_range", "hash_read", "hash_write"}


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def validate(rows):
    seen = set()
    for row in rows:
        p, s, c = row["p"], row["signal"], row["context"]
        if not all(row.get(k) for k in ("id", "source", "note")) or row["id"] in seen:
            raise ValueError("Missing field or duplicate ID")
        seen.add(row["id"])
        if p not in SCHEMA or (s, c) != ("no_hit", "unknown") and (
                c not in SCHEMA[p].get(s, "").split()):
            raise ValueError(f"Unknown observation: {p}, {s}, {c}")
        ref = row["source"]
        if ref not in {f"N{i:02}" for i in range(1, 10)} and (
                ref not in {f"E{i:02}" for i in range(1, 12)}
                or not (ROOT / "evidence" / (ref + ".png")).is_file()):
            raise ValueError(f"Invalid evidence reference: {ref}")
    if {r["p"] for r in rows} != set(PATTERNS):
        raise ValueError("Provide a record for each pattern, including negative searches")
    for p in PATTERNS:
        signals = {r["signal"] for r in rows if r["p"] == p}
        if "no_hit" in signals and len(signals) > 1:
            raise ValueError(f"Conflicting observations for {p}")


def classify(rows):
    """Summarize the fixed casebook. A source ID denotes one observation scope."""
    validate(rows)
    groups = {p: [r for r in rows if r["p"] == p] for p in PATTERNS}

    def together(p, *required):
        return any(set(required) <= {r["signal"] for r in groups[p] if r["source"] == src}
                   for src in {r["source"] for r in groups[p]})

    start = together("P3", "get_client", "start_listener")
    direct = {"P1": together("P1", "api_constant") and start,
              "P3": start, "P5": together("P5", "sms_action", "sms_status", "sms_text")}
    output = []
    for p, items in groups.items():
        refs = sorted({r["source"] for r in items})
        if direct.get(p):
            grade = "A"
            if p == "P1":
                refs += sorted({r["source"] for r in groups["P3"]})
        elif p == "P6" and together(p, "otp_field"):
            grade = "B"
        elif any(r["signal"] in CANDIDATES for r in items):
            grade = "C"
        else:
            grade = "D"
        output.append((p, grade, "+".join(refs)))
    return output


def example(data=b"abc"):
    """Encoding length demonstration with a public test string."""
    digest = hashlib.sha256(data).digest()
    return len(digest), base64.b64encode(digest).decode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "data/observations.csv")
    parser.add_argument("--out", type=Path, help="Write a new CSV; existing files are preserved")
    args = parser.parse_args()
    rows = read_csv(args.input)
    result = classify(rows)
    print(f"observations={len(rows)} patterns={len(result)}")
    for p, grade, sources in result:
        print(f"{p:3}  {grade}  {sources}")
    count = Counter(grade for _, grade, _ in result)
    print(" ".join(f"{k}={count[k]}" for k in "ABCD"))
    length, value = example()
    print(f"abc: SHA-256 bytes={length} Base64 chars={len(value)}")
    print(value)
    if args.out:
        with args.out.open("x", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(["pattern", "grade", "sources"])
            writer.writerows(result)


if __name__ == "__main__":
    main()
