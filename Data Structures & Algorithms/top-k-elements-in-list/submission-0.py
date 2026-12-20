class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        result = sorted(count, key = count.get, reverse = True)  #descending order 降序

        return result[:k]