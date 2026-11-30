# Cambio de monedas ilimitadas - Tabulación 2D

n, amount = map(int, input().split())
coins = list(map(int, input().split()))

coins_sorted = sorted(coins)
coins_used = []

for coin in coins_sorted:
    if coin <= amount:
        coins_used.append(coin)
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
    for a in range(1, amount+1):
        wo_coin = matrix[row-1][a]                                  # wo_coin = without coin
        if coin > a:
            matrix[row][a] = wo_coin
        else:
            w_coin = matrix[row][a - coin]
            matrix[row][a] = wo_coin + w_coin

answer = matrix[-1][-1]
print(answer)

# Get-ChildItem test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 2a.py }
# Get-Content test-h.txt | python 2a.py