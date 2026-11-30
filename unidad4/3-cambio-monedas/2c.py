# Cambio de monedas ilimitadas - Funciones

x, n = map(int, input().split())            #   n = amount
c = list(map(int, input().split()))

# 2d tabulation

def getWays2D(n, c):
    coins_sorted = sorted(c)
    coins_used = []

    for coin in coins_sorted:
        if coin <= n:
            coins_used.append(coin)
        else:
            break

    num_coins = len(coins_used)
    matrix = []

    for row in range(num_coins + 1):                  # Base case
        new_row = [1] + [0] * n
        matrix.append(new_row)

    for row in range(1, num_coins + 1):               # Tabulation
        coin = coins_used[row - 1]
        for a in range(1, n + 1):
            wo_coin = matrix[row - 1][a]
            if coin > a:
                matrix[row][a] = wo_coin
            else:
                w_coin = matrix[row][a - coin]
                matrix[row][a] = wo_coin + w_coin

    return matrix[-1][-1]

print(getWays2D(n, c))

# 1d tabulation

def getWays1D(n, c):
    coins_sorted = sorted(c)
    coins_used = []

    for coin in coins_sorted:
        if coin <= n:
            coins_used.append(coin)
        else:
            break

    matrix = [1] + [0] * n                     # Base case
    # Tabulation
    for coin in coins_used:                         # Tabulation
        for a in range(coin, n + 1):           # Starts at the same value as coin, ensuring the coin fits
            matrix[a] += matrix[a - coin]

    return matrix[-1]

print(getWays1D(n, c))

# Get-ChildItem test-[a-h].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 2c.py }
# Get-Content test-h.txt | python 2c.py