# Lab 3 Report: Data Structures

- **Name:** Mark Dominic S. Gavia
- **Section:** CPE3-01
- **Date:** 2026-12-17
- **Course:** CPE 038 – Software Design

## 1. Prediction Table

| Task | Your prediction | Actual output | Same? If not, why? |
| :--- | :--- | :--- | :--- |
| Queue | Thought `popleft()` would add 3 customers to the left instead of removing them | `Served: ['C1', 'C2', 'C3']`, `Waiting: ['C4', 'C5', 'C6']` | No — `popleft()` removes and returns elements from the front (left) in FIFO order; `append()` is what adds elements. |
| Stack | Thought `pop()` might add/keep actions instead of removing the last 3 | `Remaining actions: ['type A', 'type B']` | No — `pop()` removes the last added elements from the top/right in LIFO order, undoing `'delete'`, `'type C'`, and `'bold'`. |
| Dictionary | Expected item counts: `coffee: 3`, `tea: 2`, `bread: 1` | `coffee: 3`, `tea: 2`, `bread: 1` | Yes — counting with `counts.get(item, 0) + 1` maps each unique menu key to its total occurrences. |
| Set | Expected 4 unique visitors (`U1`–`U4`) | `Unique visitor count: 4`, `Visitors (sorted): ['U1', 'U2', 'U3', 'U4']` | Yes — `set(log)` drops duplicate IDs automatically, and `sorted()` arranges them alphabetically. |

## 2. Actual Output (`lab3/tasks.py`)

```text
Queue:
  Served: ['C1', 'C2', 'C3']
  Waiting: ['C4', 'C5', 'C6']

Stack:
  Remaining actions: ['type A', 'type B']

Dictionary:
  coffee: 3
  tea: 2
  bread: 1

Set:
  Unique visitor count: 4
  Visitors (sorted): ['U1', 'U2', 'U3', 'U4']
```

## 3. Analysis Questions

3. **Why is `deque` better than a `list` for the queue task (Python Software Foundation, n.d.)?**
   Removing from the front of a `list` with `pop(0)` requires shifting every remaining element one position to the left, which takes $O(n)$ time and slows down as the list grows. `collections.deque` is designed for fast appends and pops from both ends (`popleft()`), running in $O(1)$ time.

4. **What would go wrong if you used a `list` instead of a `set` to count unique visitors?**
   A `list` allows duplicate entries, so `len(log)` would count repeat visits (returning `6` instead of `4` unique visitors). To get unique visitors with a `list`, you would have to manually check `if visitor not in unique_list` for every entry, which is slower ($O(n)$ per check) and more error-prone than a `set`, which removes duplicates automatically.

## 4. Reflection (3 to 5 sentences each)

1. **Which prediction in Lab 3 was wrong, and what did you learn from it?**
   Even though I understood FIFO and LIFO conceptually, I mixed up the method behavior during the Queue and Stack tasks—I initially thought `pop()` and `popleft()` added items (with `popleft()` adding to the left) rather than removing them. Seeing the actual outputs taught me to separate insertion methods (`append()`) from removal methods (`pop()` from the right end of a stack, and `popleft()` from the front end of a `deque`). Tracing the exact list/deque state after each call made the difference clear.

2. **Where could you use a dictionary or a set in your future project?**
   In our **MesaVerte Residences CDO Integrated Maintenance Management System**, a dictionary is ideal for counting active workload tickets per technician (`{"Tech 1": 2, "Tech 2": 1}`) or summarizing maintenance tickets and costs per routine category (`{"Plumbing": 12, "Electrical": 8}`). A set can track unique units with open maintenance tickets or unique technicians currently assigned across Towers 1–3 without duplicate counts when aggregating shift logs. *(Review/adjust in your own words if needed.)*

## 5. AI Tool Disclosure

AI assistance (Antigravity) was used to help verify Python syntax, check `collections.deque` usage, and organize the report formatting. I have reviewed every line in `lab3/tasks.py` and can explain how the queue, stack, dictionary, and set operations work.
