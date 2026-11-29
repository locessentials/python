# Mínimo número de monedas - Recursiva

n, amount = map(int, input().split())
coins = list(map(int, input().split()))

def solve(remaining, coins):                      # remaining amount
    if remaining == 0:
        return 0

    best = float("inf")

    for coin in coins:
        if coin <= remaining:
            subproblem = solve(remaining - coin, coins)
            if subproblem != -1:
                best = min(best, 1 + subproblem)

    return -1 if best == float("inf") else best

print(solve(amount, coins))

# Get-ChildItem 1test-[a-g].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 1a.py }
# Get-Content 1test-h.txt | python 1a.py