class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        help_map = {}
        for num in nums:
            help_map[num] = help_map.get(num,0) + 1
        
        buckets = [[] for _ in range(len(nums)+1)]
        
        for key, value in help_map.items():
            buckets[value].append(key)
        
        for i in reversed(range(len(buckets))):
            result.extend(buckets[i][:k])
            if len(result) == k:
                return result
        

        
        
        