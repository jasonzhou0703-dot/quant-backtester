from main import read_prices, backtest_stop_rules

data = read_prices("data/prices.csv")

stop_losses = [0.01, 0.02, 0.03, 0.05]
take_profit = 0.05

for stop_loss in stop_losses:
    result = backtest_stop_rules(data, stop_loss, take_profit)
    print(stop_loss, result["sell_date"], result["reason"], round(result["profit_pct"], 4))