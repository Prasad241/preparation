from collections import deque

# Initialize an empty queue
queue = deque()

# Enqueue (add items to the back)
queue.append("Task 1")
queue.append("Task 2")
queue.append("Task 3")

# Peek at the front item without removing it
print("Front item:", queue[0])  # Output: Task 1

# Dequeue (remove and return the front item)
first_out = queue.popleft()
print("Removed:", first_out)    # Output: Task 1
print("Remaining:", list(queue)) # Output: ['Task 2', 'Task 3']

# Check if empty
is_empty = len(queue) == 0
