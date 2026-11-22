# Given a sorted array of integers, arr, a target value, target, and a positive integer, k,
# return whether the number of occurrences of the target in the array is a multiple of k.

# Example 1: arr = [1, 2, 2, 2, 2, 2, 2, 3], target = 2, k = 3
# Output: True. 2 occurs 6 times, which is a multiple of 3.

# Example 2: arr = [1, 2, 2, 2, 2, 2, 2, 3], target = 2, k = 4
# Output: False. 2 occurs 6 times, which is not a multiple of 4.

# Example 3: arr = [1, 2, 2, 2, 2, 2, 2, 3], target = 4, k = 3
# Output: True. 4 occurs 0 times, and 0 is a multiple of any number.


# [1, 2, 2, 2, 2, 2, 2, 3]
#                       i
# counter = 6
# return counter%k == 0
# O(n)

# arr = [1, 2, 2, 2, 2, 2, 2, 3]
# target = 2
# k = 3


def sol(arr, target, k):

    left = bisect_left(arr, target)
    right = bisect_right(arr, target)

    counter = right - left

    return counter % k == 0


def bisect_left(arr, target):
    l, r = 0, len(arr)

    while l < r:
        mid = (l + r) // 2

        if arr[mid] < target:
            l = mid + 1
        else:
            r = mid

    return l


def bisect_right(arr, target):
    l, r = 0, len(arr)

    while l < r:
        mid = (l + r) // 2

        if arr[mid] <= target:
            l = mid + 1
        else:
            r = mid

    return l


# print(sol(arr, target, k))


# Given three integers a > 1, p ≥ 0, and m > 1, compute a^p % m while avoiding storing intermediate values much larger than m.
# The basic recurrence relation for powers is:
# a^0 = 1
# For p > 0, a^p = a * a^(p-1)
# When it comes to the modulo operation, we can apply it at each step without affecting the result:
# a^0 % m = 1
# For p > 0, a^p % m = (a * (a^(p-1) % m)) % m

# Example 1: a = 2, p = 5, m = 100
# Output: 32

# Example 2: a = 2, p = 5, m = 30
# Output: 2

# Example 3: a = 123456789, p = 987654321, m = 1000000007
# Output: 652541198

# Example 4: a = 3, p = 1, m = 5
# Output: 3

# Example 5: a = 5, p = 3, m = 7
# Output: 6

a = 2
p = 5
m = 30


def sol2(a, p, m):  # a^p % m = (a * (a^(p-1) % m)) % m

    if p == 1:
        return a % m

    if p % 2 == 0:
        interm = sol(a, p // 2, m)
        interm *= interm
    else:
        interm = sol(a, p - 1, m) * a

    return interm % m


print(sol2(a, p, m))
