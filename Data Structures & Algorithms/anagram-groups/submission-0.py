class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = {}
        for word in strs:
            key = ''.join(sorted(word))
            grouped.setdefault(key,[]).append(word)
        return list(grouped.values())
        
        