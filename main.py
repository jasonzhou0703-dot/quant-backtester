import csv

def read_prices(path):
    result = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            date = row["date"]
            price = float(row["close"])
            result.append((date,price))
    return result

print(read_prices("data/prices.csv"))

data = read_prices("data/prices.csv")

def daily_returns(prices):
    result = []
    for i in range(1, len(prices)):
        change = prices[i][1]/prices[i-1][1] - 1
        result.append(change)
    return result

print(daily_returns(data))