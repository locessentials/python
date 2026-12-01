# Reconstruir monedas usadas (mínimo de monedas, suministro limitado) - Tabulación 2D

n, amount = map(int, input().split())
coins = list(map(int, input().split()))
limits = list(map(int, input().split()))

pairs = sorted(zip(coins, limits), key=lambda x: x[0])
coins_used = []
limits_used = []

for coin, limit in pairs:
    if coin <= amount:
        if limit > 0:
            coins_used.append(coin)
            limits_used.append(limit)
    else:
        break

rows = len(coins_used) + 1
cols = amount + 1
matrix = [[float("inf")] * cols for _ in range(rows)]
matrix[0][0] = 0

for r in range(1, rows):
    coin = coins_used[r - 1]
    limit = limits_used[r - 1]
    matrix[r][0] = 0
    for c in range(1, cols):
        best = matrix[r - 1][c]
        max_k = min(limit, c // coin)
        for k in range(1, max_k + 1):
            prev = matrix[r - 1][c - k * coin]
            if prev != float("inf") and k + prev < best:
                best = k + prev
        matrix[r][c] = best

answer = -1 if matrix[rows - 1][amount] == float("inf") else matrix[rows - 1][amount]
chosen_coins = []

if answer != -1:
    r = rows - 1
    c = amount
    while r > 0 and c > 0:
        coin = coins_used[r - 1]
        limit = limits_used[r - 1]
        if matrix[r][c] == matrix[r - 1][c]:
            r -= 1
            continue
        max_k = min(limit, c // coin)
        for k in range(1, max_k + 1):
            prev = matrix[r - 1][c - k * coin]
            if prev != float("inf") and matrix[r][c] == k + prev:
                chosen_coins.extend([coin] * k)
                c -= k * coin
                break
        r -= 1

print(answer)
print(chosen_coins)

# Get-ChildItem test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 6b.py }
# Get-Content test-h.txt | python 6b.py