import numpy as np

data = np.genfromtxt(
    'stock_prices.csv',
    delimiter=',',
    skip_header=1
)

dates = data[:, 0]
open_prices = data[:, 1]
high_prices = data[:, 2]
low_prices = data[:, 3]
close_prices = data[:, 4]
volume = data[:, 5]
#daily returns
daily_returns = np.diff(close_prices) / close_prices[:-1]
print("Daily Returns:")
print(daily_returns)
#volatility
volatility = np.std(daily_returns)
print(f"Stock Volatility: {volatility:.4f}")
#moving avg
def moving_average(prices, window=3):
    return np.convolve(prices, np.ones(window)/window, mode='valid')

ma_3 = moving_average(close_prices, 3)
print("3-Day Moving Average:", ma_3)
#best&worst day
best_day = np.argmax(daily_returns)
worst_day = np.argmin(daily_returns)

print(f"Best Day Return: {daily_returns[best_day]:.2%}")
print(f"Worst Day Return: {daily_returns[worst_day]:.2%}")

avg_volume = np.mean(volume)
high_volume_days = volume > avg_volume

print("Average Volume:", avg_volume)
print("High Volume Days:", np.sum(high_volume_days))
