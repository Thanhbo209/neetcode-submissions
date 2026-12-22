class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if not strs:
            return []

        hash_map = {}

        for s in strs:
            key = "".join(sorted(s))
            if key not in hash_map:
                hash_map[key] = []
            hash_map[key].append(s)

        return list(hash_map.values())
