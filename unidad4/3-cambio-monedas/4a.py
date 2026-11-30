# Mínimo número de monedas limitadas - Tabulación 2D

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
    elif coin > amount:
        break

matrix = []

c = len(coins_used)
columns = amount + 1

# Base case
for row in range(c+1):
    new_row = [float("inf")] * columns
    new_row[0] = 0
    matrix.append(new_row)

# Tabulation
for row in range(1, c+1):
    coin = coins_used[row-1]
    limit = limits_used[row-1]
    for a in range(1, columns):
        best = float("inf")
        max_k = min(limit, a // coin)
        for k in range(max_k + 1):
            prev_coins = matrix[row-1][a - k * coin]
            if prev_coins != float("inf"):
                best = min(best, k + prev_coins)
        matrix[row][a] = best

num_coins_used = matrix[-1][-1]
print(-1 if num_coins_used == float("inf") else num_coins_used)

# Get-ChildItem test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 4a.py }
# Get-Content test-h.txt | python 4a.py