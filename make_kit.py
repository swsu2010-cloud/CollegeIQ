from pathlib import Path
from model import report

folder = Path(__file__).parent / "test-kit"
courses = []
for year, rows in enumerate([
    ["Algebra I | Standard | A", "English 9 | Standard | B+", "Biology | Honors | A-", "World History | Standard | B"],
    ["Geometry | Honors | B?", "English 10 | Standard | A-", "Intro to Programming | Standard | A", "Chemistry | Standard | B+"],
    ["Algebra II | Honors | A-", "English 11 | Honors | B+", "Computer Science | AP | A", "Physics | Honors | A-"],
], 9):
    courses += [f"{year} | Full year | {s}" for s in rows]
    (folder / f"grade-{year}.pdf").write_bytes(report(f"Aarav Mehta / Grade {year} transcript", [
        ("Summit Grove High School", ["Cumulative academic record    /    Letter grades    /    Unofficial sample"]),
        ("Grade  |  Term  |  Course  |  Level  |  Result", courses),
        ("Registrar note", ["Geometry correction: the confirmed mark is B+. Review before importing." if year==10 else "Full-year courses only."]),
    ]))
    courses = [s.replace("B?", "B+") for s in courses]

(folder / "project.pdf").write_bytes(report("Soccer vision experiment", [
    ("Project: Ball or cone?", ["Aarav Mehta / Grade 9 / Spring"]),
    ("Result: 8 of 10 correct on grass, 4 of 10 in the gym.", ["The same pictures were never used for both training and testing."]),
    ("Next question", ["Did the model learn the background? Try each object in both locations."])
]))
