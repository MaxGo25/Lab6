stocks = {
    'FB': 10.75,
    'ACME': 45.23,
    'AAPL': 612.78,
    'IBM': 205.55,
    'HPQ': 37.2
}

sorted_stocks = sorted(stocks.items(), key=lambda x: x[1])

for keys, values in sorted_stocks:
    print(values, keys)

