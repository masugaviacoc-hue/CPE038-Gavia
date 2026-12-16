from collections import deque

customers = ['C1', 'C2', 'C3', 'C4', 'C5', 'C6']
actions = ['type A', 'type B', 'bold', 'type C', 'delete']
orders = ['coffee', 'tea', 'coffee', 'bread', 'coffee', 'tea']
log = ['U3', 'U1', 'U3', 'U2', 'U1', 'U4']

# 1. Queue: serve 3 customers in arrival order using deque.popleft()
queue = deque(customers)
served = []
for _ in range(3):
    served.append(queue.popleft())

print("Queue:")
print("  Served:", served)
print("  Waiting:", list(queue))

# 2. Stack: push actions in order onto a list, then undo the last 3 with pop()
stack = []
for action in actions:
    stack.append(action)

for _ in range(3):
    stack.pop()

print("\nStack:")
print("  Remaining actions:", stack)

# 3. Dictionary: count orders per item
order_counts = {}
for item in orders:
    order_counts[item] = order_counts.get(item, 0) + 1

print("\nDictionary:")
for item, count in order_counts.items():
    print(f"  {item}: {count}")

# 4. Set: count and print unique visitors (sorted)
unique_visitors = set(log)
print("\nSet:")
print("  Unique visitor count:", len(unique_visitors))
print("  Visitors (sorted):", sorted(unique_visitors))
