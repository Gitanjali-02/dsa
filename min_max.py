
def maxProfit(prices):
    min_price = prices[0]
    profit = 0

    for price in prices:
        if price < min_price:
            min_price = price

        current_profit = price - min_price

        if current_profit > profit:
            profit = current_profit

    return profit

prices = [7, 1, 5, 3, 6, 4]

print(maxProfit(prices))
