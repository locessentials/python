# Mínimo número de monedas limitadas - Recursiva con memorización

n, amount = map(int, input().split())
coins = list(map(int, input().split()))
limits = list(map(int, input().split()))

memo = {}

def solve(idx, remaining):                          # idx = coin index, remaining = remaining amount
    if remaining == 0:
        return 0
    if idx == len(coins):
        return -1

    state = (idx, remaining)
    if state in memo:
        return memo[state]

    coin = coins[idx]
    limit = limits[idx]
    best = float("inf")
    max_k = min(limit, remaining // coin)

    for k in range(max_k + 1):
        subproblem = solve(idx + 1, remaining - k * coin)
        if subproblem != -1:
            best = min(best, k + subproblem)

    result = -1 if best == float("inf") else best
    memo[state] = result
    return result

print(solve(0, amount))

# Get-ChildItem test-[a-g].txt | Sort-Object Name | ForEach-Object { Get-Content $_.FullName | python 4b.py }
# Get-Content test-h.txt | python 4b.py