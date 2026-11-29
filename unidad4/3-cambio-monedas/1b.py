# Mínimo número de monedas - Tabulación

n, amount = map(int, input().split())
coins = list(map(int, input().split()))

matrix = []

columns = amount + 1

# Initial table
for row in range(n+1):
    new_row = [float("inf")] * columns
    matrix.append(new_row)

# Set column 0 values (for amount = 0) to 0
for row in range(n + 1):
    matrix[row][0] = 0

# Fill in the rows with 
for row in range(1, n+1):
    coin = coins[row-1]
    for column in range(1, columns):
        if coin > column:
            matrix[row][column] = matrix[row - 1][column]
        else:
            no_coin = matrix[row-1][column]
            with_coin = 1 + matrix[row][column - coin]
            matrix[row][column] = min(no_coin, with_coin)

num_coins = matrix[-1][-1]
print(-1 if num_coins == float("inf") else num_coins)

# Get-ChildItem 1test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 1b.py }
# Get-Content 1test-h.txt | python 1b.py
