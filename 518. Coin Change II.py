class Solution:
    def change(self, amount: int, coins: list[int]) -> int:

        dp = [0] * (amount + 1)
        dp[0] = 1

        for coin in coins:
            for i in range(coin, amount + 1):
                dp[i] += dp[i - coin]
        return dp[-1]

        # def backtracking(i, curr_num):
        #     if i >= len(coins) or curr_num > amount:
        #         return 0
        #     if curr_num == amount:
        #         return 1

        #     return backtracking(i+1, curr_num) + backtracking(i, curr_num + coins[i])

        # return backtracking(0, 0)
