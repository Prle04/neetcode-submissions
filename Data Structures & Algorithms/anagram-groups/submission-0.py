class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        help_map = {}

        for s in strs:
            key = ''.join(sorted(s))
            help_map.setdefault(key, []).append(s)

        return list(help_map.values())