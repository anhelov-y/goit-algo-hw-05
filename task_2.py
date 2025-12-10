def binary_search_upper(arr, target):
    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound = None

    while left <= right:
        iterations += 1
        mid = (left + right) // 2

        if arr[mid] >= target:
            upper_bound = arr[mid]  # можливий кандидат
            right = mid - 1
        else:
            left = mid + 1

    return iterations, upper_bound


# приклад використання
arr = [1.1, 2.3, 2.4, 5.6, 7.9, 9.0]
iters, ub = binary_search_upper(arr, 2.35)

print("Iterations:", iters)
print("Upper bound:", ub)