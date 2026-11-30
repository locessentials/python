# Cambio de monedas limitadas - Tabulación 2D

n, amount = map(int, input().split())
coins = list(map(int, input().split()))
limits = list(map(int, input().split()))

pairs_sorted = sorted(zip(coins, limits))
coins_used = []
limits_used = []

for coin, limit in pairs_sorted:
    if coin <= amount and limit > 0:
        coins_used.append(coin)
        limits_used.append(limit)
    else:
        break

matrix = []

c = len(coins_used)

# Base case
for row in range(c+1):
    new_row = [1] + [0] * amount
    matrix.append(new_row)

# Tabulation
for row in range(1, c+1):
    coin = coins_used[row-1]
    limit = limits_used[row-1]
    for a in range(1, amount+1):
        total = 0
        max_k = min(limit, a // coin)                       # a // coin gives the quotient
        for k in range(max_k + 1):
            total += matrix[row-1][a - k * coin]
        matrix[row][a] = total

answer = matrix[-1][-1]
print(answer)

# Get-ChildItem test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 3.py }
# Get-Content test-h.txt | python 3.py