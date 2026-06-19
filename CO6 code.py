# Income Tax Subset Sum Problem

deductions = [50000, 30000, 25000, 15000, 12000, 8000, 5000]
target = 100000

n = len(deductions)

# DP Table
dp = [[False] * (target + 1) for _ in range(n + 1)]

# Base Case
for i in range(n + 1):
    dp[i][0] = True

# Build DP Table
for i in range(1, n + 1):
    for total in range(1, target + 1):

        dp[i][total] = dp[i - 1][total]

        if total >= deductions[i - 1]:
            dp[i][total] = (
                dp[i][total] or
                dp[i - 1][total - deductions[i - 1]]
            )

# Check if subset exists
if not dp[n][target]:
    print(f"No subset exists with sum = ₹{target}")

else:
    print(f"Subset exists with sum = ₹{target}")

    # Backtracking to find selected deductions
    subset = []

    i = n
    total = target

    while i > 0 and total > 0:

        if not dp[i - 1][total]:
            subset.append(deductions[i - 1])
            total -= deductions[i - 1]

        i -= 1

    print("\nSelected Deductions:")

    for value in subset:
        print(f"Rs.{value}")