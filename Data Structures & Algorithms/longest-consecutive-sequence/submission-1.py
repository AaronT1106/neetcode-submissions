class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        longest = 0

        for i in nums:
            seen.add(i)

        for i in seen:
            if i-1 not in seen:
                count = 1
                while count+i in seen:
                    count+=1
                if count > longest:
                    longest = count

        return longest
