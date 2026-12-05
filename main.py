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


def backtest_stop_rules(prices, stop_loss, take_profit):
    buy_date, buy_price = prices[0]            
    sell_date, sell_price = prices[-1]        
    reason = "end_of_data"

    for date, price in prices[1:]:             
        change_from_buy = price / buy_price - 1

        if change_from_buy <= -stop_loss:      
            sell_date, sell_price, reason = date, price, "stop_loss"
            break
        if change_from_buy >= take_profit:    
            sell_date, sell_price, reason = date, price, "take_profit"
            break

    profit_pct = sell_price / buy_price - 1
    return {
        "buy_date": buy_date,
        "buy_price": buy_price,
        "sell_date": sell_date,
        "sell_price": sell_price,
        "reason": reason,
        "profit_pct": profit_pct,
    }

print(backtest_stop_rules(data, 0.02, 0.03))
print(backtest_stop_rules(data, 0.30, 0.30))
