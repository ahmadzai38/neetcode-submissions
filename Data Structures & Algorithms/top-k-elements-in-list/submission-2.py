class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        store = {}
        arr = []
        for i in range(len(nums)+1):
            arr.append([])
        for i in range(len(nums)):
            if nums[i] in store:
                store[nums[i]] +=1
            else:
                store[nums[i]] =1
        for key,v in store.items():
            arr[v].append(key)
        res = []
        for n in range(len(arr) -1, 0, -1):
            for l in arr[n]:
                res.append(l)
                if len(res) == k:
                    return res