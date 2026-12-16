records = [
    ("S01", 85, 90, 78),
    ("S02", 70, 65, 72),
    ("S03", 92, 88, 95),
    ("S04", 60, 74, 68),
    ("S05", 79, 81, 84),
]  # (student ID, score 1, score 2, score 3)


class Student:
    def __init__(self, sid, scores):
        self.sid = sid
        self.scores = scores

    def average(self):
        return sum(self.scores) / len(self.scores)

    def status(self):
        return "PASSED" if self.average() >= 75 else "FAILED"


def summary(students):
    for student in students:
        print(f"{student.sid}: {student.average():.2f} - {student.status()}")
    class_avg = sum(s.average() for s in students) / len(students)
    print(f"Class Average: {class_avg:.2f}")


if __name__ == "__main__":
    students = [Student(record[0], list(record[1:])) for record in records]
    summary(students)
