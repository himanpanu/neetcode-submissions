class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashSet = set(nums)
        sequenceStarts = []
        if len(nums) < 2:
            return len(nums)
        for i in nums:
            if i - 1 in hashSet or i + 1 not in hashSet:
                continue
            else:
                sequenceStarts.append(i)
        currentLongest = 1       
        for seq in sequenceStarts:
            longest = 0
            i = seq
            while i in hashSet:
                longest += 1
                i+= 1
            if longest > currentLongest:
                currentLongest = longest

        return currentLongest
        