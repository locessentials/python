# Número de permutaciones (formas ordenadas) - Tabulación 1D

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
for a in range(1, amount + 1):
    for coin in coins_used:
        if coin <= a:
            matrix[a] += matrix[a - coin]

answer = matrix[-1]
print(answer)

# Get-ChildItem test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 5.py }
# Get-Content test-h.txt | python 5.py