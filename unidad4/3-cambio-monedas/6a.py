# Reconstruir monedas usadas (mínimo de monedas, suministro ilimitado) - Tabulación 2D

n, amount = map(int, input().split())
coins = list(map(int, input().split()))

coins_sorted = sorted(coins)
coins_used = []

for coin in coins_sorted:
    if coin <= amount:
        coins_used.append(coin)
    else:
        break

rows = len(coins_used) + 1
cols = amount + 1
matrix = [[float("inf")] * cols for _ in range(rows)]
matrix[0][0] = 0

for r in range(1, rows):
    coin = coins_used[r - 1]
    matrix[r][0] = 0
    for c in range(1, cols):
        without_coin = matrix[r - 1][c]
        with_coin = float("inf")
        if coin <= c and matrix[r][c - coin] != float("inf"):
            with_coin = 1 + matrix[r][c - coin]
        matrix[r][c] = min(without_coin, with_coin)

answer = -1 if matrix[rows - 1][amount] == float("inf") else matrix[rows - 1][amount]
chosen_coins = []

if answer != -1:
    r = rows - 1
    c = amount
    while r > 0 and c > 0:
        coin = coins_used[r - 1]
        if coin <= c and matrix[r][c] == 1 + matrix[r][c - coin]:
            chosen_coins.append(coin)
            c -= coin
        else:
            r -= 1

print(answer)
print(chosen_coins)

# Get-ChildItem test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 6a.py }
# Get-Content test-h.txt | python 6a.py