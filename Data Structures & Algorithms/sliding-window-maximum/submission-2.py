import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        result = []

        for r in range(len(nums)):
            # Add current value and index to heap
            heapq.heappush(heap, (-nums[r], r))

            # Remove expired elements from the top
            while r - heap[0][1] >= k:
                heapq.heappop(heap)

            # Append maximum once window reaches size k
            if r >= k - 1:
                result.append(-heap[0][0])

        return result