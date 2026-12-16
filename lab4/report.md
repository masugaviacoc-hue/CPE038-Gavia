# Lab 4 Report: Recursion

- **Name:** Mark Dominic S. Gavia
- **Section:** CPE3-01
- **Date:** 2026-12-17
- **Course:** CPE 038 – Software Design

## 1. Trace Tables & Program Output

### Factorial Trace Table (`factorial(4)`)

| Call | Waits for | Returns |
| :--- | :--- | :--- |
| `factorial(4)` | `factorial(3)` | `24` |
| `factorial(3)` | `factorial(2)` | `6` |
| `factorial(2)` | `factorial(1)` | `2` |
| `factorial(1)` | None (base case) | `1` |

### Binary Search Trace Table (`data = [3, 8, 15, 21, 34, 42, 57, 63]`)

| Search for | Calls (`low`, `high`, `mid`) | Result |
| :--- | :--- | :--- |
| `34` | `(0, 7, 3)` → `(4, 7, 5)` → `(4, 4, 4)` | `4` |
| `40` | `(0, 7, 3)` → `(4, 7, 5)` → `(4, 4, 4)` → `(5, 4, None)` | `-1` |

### Verified Output (`lab4/recursion.py`)

```text
factorial(4): 24
count_items(menu): 8
depth(menu): 3

binary_search for 34:
  low=0, high=7, mid=3 (data[mid]=21)
  low=4, high=7, mid=5 (data[mid]=42)
  low=4, high=4, mid=4 (data[mid]=34)
  Result: 4

binary_search for 40:
  low=0, high=7, mid=3 (data[mid]=21)
  low=4, high=7, mid=5 (data[mid]=42)
  low=4, high=4, mid=4 (data[mid]=34)
  low=5, high=4, mid=None (base case: not found)
  Result: -1
```

## 2. Base Case and Recursive Case of Each Function

| Function | Base Case | Recursive Case |
| :--- | :--- | :--- |
| `factorial(n)` | `n <= 1`: returns `1` without recursing. | Returns `n * factorial(n - 1)`, reducing `n` by `1` toward `1`. |
| `count_items(menu)` | A plain item (`not isinstance(item, list)`): adds `1` to `total`. | A nested list (`isinstance(item, list)`): calls `count_items(item)` and adds its result to `total`. |
| `depth(menu)` | A list containing no sub-lists (`max_sub_depth` stays `0`): returns `1` without recursing. | For each nested list (`isinstance(item, list)`), calls `depth(item)` to find `max_sub_depth`, then returns `1 + max_sub_depth`. |
| `binary_search(data, target, low, high)` | (1) `low > high`: returns `-1`; (2) `data[mid] == target`: returns `mid`. | If `target < data[mid]`, calls `binary_search(data, target, low, mid - 1)`; otherwise calls `binary_search(data, target, mid + 1, high)`, halving the search range each call. |

## 3. Analysis Questions

1. **What happens if a recursive function has no base case (Downey, 2024)?**
   Without a reachable base case, the function keeps calling itself indefinitely until Python reaches its call-stack limit and stops the program with a `RecursionError`.

2. **How many calls did binary search make for 34? For 40? Why is this faster than checking every item on large sorted data?**
   Binary search made **3 calls** for `34` and **4 calls** for `40` (3 midpoint comparisons plus 1 final `low > high` base-case call). On large sorted data of size $n$, each recursive step cuts the remaining search range in half ($O(\log n)$ time), whereas checking every item one by one takes up to $n$ checks ($O(n)$ time).

3. **Give one example of recursive data in a web system other than a menu.**
   A nested comment thread (where comments can contain replies, and each reply can contain further replies) or a folder/directory tree in a cloud drive.

4. **Which part of your beneficiary profile is still unclear, and how will you find out?**
   Because Maintenance Technicians were deployed on field duties across the three towers during our December 8 interview, their exact mobile workflow and clarification handoffs were documented through explanations from Ms. Chinemae S. Aldia and Front Desk Staff rather than direct technician interviews. We will clarify and validate the mobile Task Queue (`REQ-05`), status transitions (`REQ-06`), and field notes (`REQ-08`) directly with the technicians during our SRS review.

## 4. Reflection (3 to 5 sentences each)

1. **Which function was hardest to get right, and what was the bug?**
   `binary_search` was the hardest for me because it was confusing at first to follow how `low`, `high`, and `mid` changed each time the function called itself. There were moments when I had to stop and trace the code step by step because I wasn't immediately sure why the search needed to move left (`mid - 1`) or right (`mid + 1`), or when `low > high` should stop the recursion. I overcame this by printing `low`, `high`, and `mid` at the start of every call so I could watch the search window shrink until either `34` was found at index `4` or `40` hit the base case and returned `-1`.

2. **What do you expect to learn from your beneficiary next week?**
   During our follow-up SRS review with Ms. Chinemae S. Aldia and the Front Desk/Maintenance staff at MesaVerte Residences CDO, I expect to learn whether the masked vs. unmasked fields on `Sensitive / Restricted` tickets match their privacy expectations. I also want to hear directly from the Maintenance Technicians about whether updating `Acknowledge`, `Start Work`, and `Mark Resolved` on a smartphone fits their routine across Towers 1–3, and confirm any extra categories or columns needed for the Excel report export. *(Review/adjust in your own words if needed.)*

## 5. AI Tool Disclosure

AI assistance (Antigravity) was used to help check recursive base cases (`low > high` in `binary_search` and `depth` calculation) and format the trace tables. I have traced and verified every function in `lab4/recursion.py` and can explain every line submitted.
