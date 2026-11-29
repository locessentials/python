# Mínimo número de monedas - Tabulación 2D

n, amount = map(int, input().split())
coins = list(map(int, input().split()))

matrix = []

columns = amount + 1

# Initial table
for row in range(n+1):
    new_row = [float("inf")] * columns
    new_row[0] = 0
    matrix.append(new_row)

# Alternative matrix formation
# matrix = [[0] + [float("inf")] * amount for _ in range(n + 1)]

# Fill in the rows with their values
for row in range(1, n+1):
    coin = coins[row-1]
    for column in range(1, columns):
        if coin > column:
            matrix[row][column] = matrix[row - 1][column]
        else:
            wo_coin = matrix[row-1][column]                     # wo = without
            w_coin = 1 + matrix[row][column - coin]             # w = with
            matrix[row][column] = min(wo_coin, w_coin)

num_coins_used = matrix[-1][-1]
print(-1 if num_coins_used == float("inf") else num_coins_used)

# Get-ChildItem 1test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 1b.py }
# Get-Content 1test-h.txt | python 1b.py
