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
    
