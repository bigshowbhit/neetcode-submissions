class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # as we have to achieve the maxm profit then the idea would be to buy the coin at a cheaper price and sell it at a higher price  after "buying" index
        # first approach would be the 2 pointers - one starting from the start + 1 and other from the last. Compare the differnece of values and return the max differenec got so far
        mini = prices[0]
        max_profit = 0
        for num in prices:
            if num < mini:
                mini = num
            else:
                profit = num - mini
                max_profit = max(profit, max_profit)
        return max_profit




