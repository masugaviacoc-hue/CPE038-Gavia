# Lab 2 Report: Programming Paradigms

- **Name:** Mark Dominic S. Gavia
- **Section:** CPE3-01
- **Date:** 2026-12-17
- **Course:** CPE 038 – Software Design

## 1. Output Comparison (`procedural.py` vs. `oop.py`)

Both `lab2/procedural.py` and `lab2/oop.py` produced identical line-for-line output:

```text
S01: 84.33 - PASSED
S02: 69.00 - FAILED
S03: 91.67 - PASSED
S04: 67.33 - FAILED
S05: 81.33 - PASSED
Class Average: 78.73
```

## 2. Results: Extending Both Versions with Class Average

| Version | Places changed to add the class average |
| :--- | :--- |
| Procedural (`lab2/procedural.py`) | 1 function modified (`summary`), 3 lines added (`total = 0`, `total += avg`, and `print(...)`) |
| Object-oriented (`lab2/oop.py`) | 1 function modified (`summary`), 0 classes modified (`Student` untouched), 2 lines added (`class_avg = ...` and `print(...)`) |

## 3. Analysis Questions

1. **Which version was easier to extend, and why?**
   The object-oriented version (`lab2/oop.py`) was slightly easier to extend because `Student` already encapsulates each student's `average()` and `status()`. Adding the class average only required summing `s.average()` across the `students` list in `summary()`, without modifying the `Student` class at all. In the procedural version, `summary()` had to manage a running `total` alongside calculating each student's `avg` and `status`.

2. **Which version better shows objects with specialized roles? Point to the code.**
   The object-oriented version (`lab2/oop.py`) better shows objects with specialized roles. Specifically, the `Student` class bundles student data (`self.sid` and `self.scores`) with student-specific behavior (`average()` and `status()`), while `summary(students)` acts as a separate reporting function that queries each `Student` object through its methods (`student.average()`, `student.status()`).

## 4. Reflection & AI Disclosure

- **Problem encountered and how it was solved:** One of the main challenges I encountered was organizing the student data and translating the requirements into two different programming paradigms while keeping the outputs identical. I also had to figure out how functions, methods, objects, and shared data work together, and resolve a local environment issue where bare `python` hit a WindowsApps permission error (requiring `Python312\python.exe`) alongside syncing my local folder with my existing `origin/main` GitHub repository. I overcame these by breaking the task into smaller steps—building and verifying `average` and `summary` first, adapting the same logic into the `Student` class, and testing both scripts line for line.
- **AI Tool Disclosure:** AI assistance (Antigravity) was used to help troubleshoot the local Python/Git environment setup, verify script structure, and review report formatting. I reviewed every line of `lab2/procedural.py` and `lab2/oop.py` and can explain how each function, attribute, and method works.
