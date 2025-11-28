stocks = {
    'FB': 10.75,
    'ACME': 45.23,
    'AAPL': 612.78,
    'IBM': 205.55,
    'HPQ': 37.2
}
n = int(input("Enter n: "))
filtered_stocks = {}

for key, value in stocks.items():
    if value > n:
        filtered_stocks[key] = value

for key, value in filtered_stocks.items():
    print(key, value)

