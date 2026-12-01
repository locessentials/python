# Reconstruir combinaciones de cambio de monedas (suministro ilimitado) - Tabulación 2D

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
matrix = [[0] * cols for _ in range(rows)]

for r in range(rows):
    matrix[r][0] = 1

for r in range(1, rows):
    coin = coins_used[r - 1]
    for c in range(1, cols):
        matrix[r][c] = matrix[r - 1][c]
        if coin <= c:
            matrix[r][c] += matrix[r][c - coin]

ways = []


def collect_ways(r, c, current):
    if c == 0:
        ways.append(list(current))
        return
    if r == 0 or c < 0:
        return

    coin = coins_used[r - 1]
    if coin <= c:
        current.append(coin)
        collect_ways(r, c - coin, current)
        current.pop()

    collect_ways(r - 1, c, current)


collect_ways(rows - 1, amount, [])

answer = matrix[rows - 1][amount]
print(answer)
for way in ways:
    print(way)

# Get-ChildItem test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 6c.py }
# Get-Content test-h.txt | python 6c.py