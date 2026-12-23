class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        groups = {}

        for key, value in count.items():
            if value in groups:
                groups[value].append(key)
            else:
                groups[value] = [key]

        result = []
        for i in range(len(nums), 0, -1):
            if i in groups:
                for v in groups[i]:
                    result.append(v)
                    if len(result) == k:
                        return result
        return result