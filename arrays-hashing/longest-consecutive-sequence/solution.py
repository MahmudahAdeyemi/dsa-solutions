class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0
        max_count = 0
        count = 1
        nums = set(nums)
        newset = ()
        for num in nums:
            if num -1 not in nums:
                count = 1
                while(num+1 in nums):
                    count +=1
                    num +=1
                max_count = max(max_count,count)
        return max_count
        