class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapTable = defaultdict(list)
        for item in strs:
            count = [0]*26
            for c in item:
                count[ord(c) - ord('a')] += 1
            mapTable[tuple(count)].append(item)

        return list(mapTable.values())