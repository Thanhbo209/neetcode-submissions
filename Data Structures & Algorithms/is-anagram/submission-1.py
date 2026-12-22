class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        hash_map1 = {}
        hash_map2 = {}

        for ch in s:
            hash_map1[ch] = hash_map1.get(ch, 0) + 1

        for ch in t:
            hash_map2[ch] = hash_map2.get(ch, 0) + 1

        return hash_map1 == hash_map2
