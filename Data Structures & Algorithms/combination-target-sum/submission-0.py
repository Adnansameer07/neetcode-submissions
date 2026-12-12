class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return
            if i >= len(nums) or total > target:
                return

            # Decision 1: Include nums[i] (stay at index i since reuse is allowed)
            cur.append(nums[i])
            dfs(i, cur, total + nums[i])
            cur.pop()

            # Decision 2: Skip nums[i] and move to the next index
            dfs(i + 1, cur, total)

        dfs(0, [], 0)
        return res
