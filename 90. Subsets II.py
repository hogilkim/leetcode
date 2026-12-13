# solve again
# De 12, 2026 90-2
class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        res = []
        curr = []
        nums.sort()

        def backtracking(i):
            if i == len(nums):
                res.append(curr.copy())
                return

            # include
            curr.append(nums[i])
            backtracking(i + 1)

            # not include
            curr.pop()
            while i < len(nums) - 1 and nums[i] == nums[i + 1]:
                i += 1
            backtracking(i + 1)

        backtracking(0)

        return res


# solve again
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        def backtrack(part, i):

            if i >= len(nums):
                res.append(part.copy())
                return

            part.append(nums[i])
            backtrack(part, i + 1)
            part.pop()

            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            backtrack(part, i + 1)

        backtrack([], 0)
        return res
