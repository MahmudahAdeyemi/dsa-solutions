class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        mydic = {}
        for num in nums:
            mydic[num] = mydic.get(num,0)+1
        return [item[0] for item in sorted(mydic.items(), key = lambda x:x[1], reverse = True)[:k]]