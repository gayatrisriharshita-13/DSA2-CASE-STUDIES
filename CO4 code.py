def counting_sort(arr, exp):
    n = len(arr)

    output = [0] * n
    count = [0] * 10

    # Count occurrences of digits
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1

    # Convert count into cumulative count
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Build output array
    for i in range(n - 1, -1, -1):
        digit = (arr[i] // exp) % 10
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1

    # Copy output back to arr
    for i in range(n):
        arr[i] = output[i]

    print(f"After Pass (exp = {exp}): {arr}")


def radix_sort(arr):
    max_num = max(arr)

    exp = 1
    while max_num // exp > 0:
        counting_sort(arr, exp)
        exp *= 10


# Driver Code
arr = [473, 152, 681, 247, 539, 826, 715, 304]

print("Input:")
print(arr)

print("\nApplying LSD Radix Sort...\n")

radix_sort(arr)

print("\nFinal Sorted UIDs:")
print(arr)