"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""

def has_duplicates(product_ids):
    return len(product_ids) != len(set(product_ids))

# Set fits this problem well because it automatically handles duplicates, allowing for O(n) average time complexity. This was my first solution so I will keep it, even though it is not the most efficient.
# Very simple & readable solution, comparing the list size of the input, with the set size of the input. Could be improved for O(1) space complexity if scanning each element and checking if its in a collected of previous ids like so:

"""
def has_duplicates(product_ids):
    seen = set()
    for pid in product_ids:
        if pid in seen:
            return True
        seen.add(pid)
    return False
"""

# This would be more efficient for large lists, but less readable without comments.

"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""

from collections import deque

class TaskQueue:
    def __init__(self):
        self.deque = deque()

    def is_empty(self):
        return len(self.deque) == 0
    
    def add_task(self, task):
        self.deque.append(task)

    def remove_oldest_task(self):
        if self.is_empty():
            return None
        return self.deque.popleft()

# This is best solved with a queue. Where its easy to add to the back and removed from the front. FIFO structure.
# This is O(1) for all operations, and very readable. The deque from collectaions was perfect for this and made it very easy to implement, although I could have used my queue from the previous assignment as well.

"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:
    def __init__(self):
        self.seen = set()

    def add(self, value):
        self.seen.add(value)

    def get_unique_count(self):
        return len(self.seen)
    
# A set is good for this problem similarly to the first problem. As it automatically handles duplicates and allows for an O(1) avergae time complexity. You can also use the other solution from problem 1, but this made more sense to me.