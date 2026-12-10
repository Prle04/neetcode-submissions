class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        my_set = set()
        for num in nums:
            my_set.add(num)

        result = 0
        for elem in my_set:
            if elem - 1 not in my_set:
                length = 1
                while elem + length in my_set:
                    length += 1
                result = max(result,length)
        return result
