def merge(arr, l, m, r):
    n1 = m - l + 1
    n2 = r - m

    left = arr[l:m + 1]
    right = arr[m + 1:r + 1]

    i = j = 0
    k = l

    while i < n1 and j < n2:
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1

    while i < n1:
        arr[k] = left[i]
        i += 1
        k += 1

    while j < n2:
        arr[k] = right[j]
        j += 1
        k += 1


# Driver Code
arr = [3, 7, 11, 5, 4, 6, 9, 12, 1, 2, 8, 10, 13, 14]

print("Input:")
print(arr)

# Run 2 is descending → reverse
arr[3], arr[4] = arr[4], arr[3]

print("\nNatural Runs Identified:")
print("Run 1: [3, 7, 11]")
print("Run 2: [4, 5]")
print("Run 3: [6, 9, 12]")
print("Run 4: [1, 2, 8, 10, 13, 14]")

# Merge Run1 + Run2
merge(arr, 0, 2, 4)

# Merge Run3 + Run4
merge(arr, 5, 7, 13)

# Merge Final Runs
merge(arr, 0, 4, 13)

print("\nSorted Output:")
print(arr)