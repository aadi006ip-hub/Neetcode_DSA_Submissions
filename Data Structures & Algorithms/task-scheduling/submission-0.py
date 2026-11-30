from collections import Counter

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)
        f_max = max(freq.values())
        count_max = sum(1 for count in freq.values() if count == f_max)
        min_intervals = (f_max - 1) * (n + 1) + count_max

        return max(min_intervals, len(tasks))