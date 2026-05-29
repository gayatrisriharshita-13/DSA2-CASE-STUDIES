class FenwickTree:
    def __init__(self, size):
        self.size = size
        self.bit = [0] * (size + 1)

    def update(self, index, value):
        while index <= self.size:
            self.bit[index] += value
            index += index & -index

    def prefix_sum(self, index):
        total = 0
        while index > 0:
            total += self.bit[index]
            index -= index & -index
        return total

    def range_sum(self, left, right):
        return self.prefix_sum(right) - self.prefix_sum(left - 1)


spend = [1200, 800, 0, 2400, 1500, 600, 0, 0,
         3500, 0, 1100, 950, 700, 0]

ft = FenwickTree(len(spend))

for i in range(len(spend)):
    ft.update(i + 1, spend[i])

print("Fenwick Tree Array:\n")
print(ft.bit)

result = ft.range_sum(5, 12)

print("\nTotal Spend from Jan 5 to Jan 12:")
print(f"₹{result}")