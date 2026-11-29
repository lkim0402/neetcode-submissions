class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []

        for i, n in enumerate(nums):
            # if we're at the start / skipping duplicates
            if i > 0 and nums[i - 1] == n:
                continue

            # two sum over the remaining
            l = i + 1
            r = len(nums) - 1
            while (l < r):
                """
                n + nums[l] + nums[r] = 0
                """
                curSum = n + nums[l] + nums[r]
                if curSum < 0:
                    l += 1
                elif curSum > 0:
                    r -= 1
                else:
                    ans.append([n, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
        return ans