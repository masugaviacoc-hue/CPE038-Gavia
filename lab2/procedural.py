records = [
    ("S01", 85, 90, 78),
    ("S02", 70, 65, 72),
    ("S03", 92, 88, 95),
    ("S04", 60, 74, 68),
    ("S05", 79, 81, 84),
]  # (student ID, score 1, score 2, score 3)


def average(record):
    scores = record[1:]
    return sum(scores) / len(scores)


def summary(records):
    total = 0
    for record in records:
        sid = record[0]
        avg = average(record)
        total += avg
        status = "PASSED" if avg >= 75 else "FAILED"
        print(f"{sid}: {avg:.2f} - {status}")
    print(f"Class Average: {total / len(records):.2f}")


if __name__ == "__main__":
    summary(records)
