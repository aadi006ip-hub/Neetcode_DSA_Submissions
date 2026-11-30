class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)

        def heapify(heap_size: int, root_idx: int):
            largest = root_idx
            left = 2*root_idx + 1
            right = 2*root_idx + 2

            if left < heap_size and nums[left] > nums[largest]:
                largest = left

            if right < heap_size and nums[right] > nums[largest]:
                largest = right

            if largest != root_idx:
                nums[root_idx], nums[largest] = nums[largest], nums[root_idx]
                heapify(heap_size, largest)

        for i in range(n // 2 -1, -1, -1):
            heapify(n, i)

        for i in range(n-1, 0, -1):
            nums[0], nums[i] = nums[i], nums[0]
            heapify(i, 0)

        return nums
