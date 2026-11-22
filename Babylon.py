# Problem: https://leetcode.com/discuss/post/2095524/google-onsite-interview-29th-may-by-iamt-jbii/
# Each stack is (height, top_color). Merge stacks with equal heights or top colors.
# The player with no legal move loses.


class Solution:
    def canWin(self, stacks: list[tuple[int, str]]) -> bool:
        memo = {}

        def backtracking(curr):
            # Stack positions do not matter; use one key for every ordering.
            curr = tuple(sorted(curr))
            if curr in memo:
                return memo[curr]

            for i in range(len(curr) - 1):
                for j in range(i + 1, len(curr)):
                    height1, color1 = curr[i]
                    height2, color2 = curr[j]
                    if height1 == height2 or color1 == color2:
                        remaining = curr[:i] + curr[i + 1:j] + curr[j + 1:]
                        # Either stack can go on top, determining the new top color.
                        for color in {color1, color2}:
                            next_state = remaining + ((height1 + height2, color),)
                            if not backtracking(next_state):
                                memo[curr] = True
                                return True

            memo[curr] = False
            return False

        return backtracking(stacks)


if __name__ == "__main__":
    stacks = [(1, color) for color in "RGBY" for _ in range(3)]
    print("First player" if Solution().canWin(stacks) else "Second player")
