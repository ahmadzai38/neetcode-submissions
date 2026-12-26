class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        store = set(nums)
        #/for i in nums:
         #   if i in store:
          #      return True
           # store.add(i)
        #return False
        if len(store) == len(nums):
            return False
        else:
            return True
