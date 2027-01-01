class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict_list = set()
        for i in nums:
            if i in dict_list:
                return True
            dict_list.add(i)
        return False
