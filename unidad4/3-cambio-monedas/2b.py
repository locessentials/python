# Cambio de monedas ilimitadas - Tabulación 1D

n, amount = map(int, input().split())
coins = list(map(int, input().split()))

coins_sorted = sorted(coins)
coins_used = []

for coin in coins_sorted:
    if coin <= amount:
        coins_used.append(coin)
    else:
        break

# Base case
matrix = [1] + [0] * amount

# Tabulation
for coin in coins_used:
    for a in range(coin, amount + 1):       # starts at the same value as coin, ensuring the coin fits
        matrix[a] += matrix[a - coin]

answer = matrix[-1]
print(answer)

# Get-ChildItem test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 2a.py }
# Get-Content test-h.txt | python 2a.py