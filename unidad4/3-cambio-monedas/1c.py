# Mínimo número de monedas - Tabulación 1D

n, amount = map(int, input().split())
coins = list(map(int, input().split()))

num_coins = [0] + [float("inf")] * amount

for coin in coins:
    for a in range(coin, amount + 1):
            num_coins[a] = min(num_coins[a], 1 + num_coins[a - coin])

answer = num_coins[-1]
print(-1 if answer == float("inf") else answer)

# Get-ChildItem 1test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 1c.py }
# Get-Content 1test-h.txt | python 1c.py
