class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash = {}
        for i, j in enumerate(nums):
            diff = target - j
            if diff in hash: #checks to see if 7-3=4 is in the hash since its not it moves to the end return statement
                return [hash[diff],i]
            hash[j] = i #j is equal to 3 and i is equal to 0 (hash[3] = 0) now it looks like: {3: 0}
            #this is a python dictionary with key and value in this case key is the num j and value is the index i
            # what its basically saying is store number j which is 3 to index i which is 0 so it looks like {3:0} 