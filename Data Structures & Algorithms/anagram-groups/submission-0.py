class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapTable = {}
        for item in strs:
            sortedItem = "".join(sorted(item))
            if sortedItem in mapTable:
                mapTable[sortedItem].append(item)
            else:
                mapTable[sortedItem] = [item]

        return list(mapTable.values())