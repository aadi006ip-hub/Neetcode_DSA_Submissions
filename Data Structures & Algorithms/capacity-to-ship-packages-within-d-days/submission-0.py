class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left, right = max(weights), sum(weights)

        def can_ship(capacity: int) -> bool:
            days_needed = 1
            curr_load = 0

            for w in weights:
                if curr_load + w > capacity:
                    days_needed += 1
                    curr_load = 0
                curr_load += w
            return days_needed <= days

        while left < right:
            mid = left + (right - left) // 2
            if can_ship(mid):
                right = mid 
            else:
                left = mid + 1

        return left