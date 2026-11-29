n = int(input())        # amount to make
coins = list(map(int, input().split()))

coins_sorted = sorted(coins)
coins_used = []

for coin in coins_sorted:
    if coin <= n:
        coins_used.append(coin)
    else:
        break

matrix = []

