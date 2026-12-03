class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        d = {}
        
        for i, n in enumerate(nums):
            if n not in d:
                d[n] = i
            else:
                idx = d[n]
                idx_diff = abs(i - idx)
                if (nums[i] == nums[idx]) and (idx_diff <= k):
                    return True
                else:
                    # update index
                    d[n] = i
        
        return False
