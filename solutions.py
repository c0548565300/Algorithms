#1
#input: An array A of n integers (containing both positive and negative values)
#Output: The maximum sum that can be obtained from any contiguous subarray
def max_subarray_sum(A):
    n = len(A)
    max_so_far = A[0]
    current_max = A[0]
    for i in range(1, n):
        current_max = max(A[i], current_max + A[i])
        if current_max > max_so_far:
            max_so_far = current_max
    return max_so_far
#2
#Input: Key and value for Set/Get operations, or value for SetAll.
#Output: The value at a given key for Get operation.
class FastSetAll:
    def __init__(self, size):
        self.table = [[0, 0] for _ in range(size)]
        self.global_val = 0
        self.global_time = 0
        self.timer = 0

    def set(self, key, val):
        self.timer += 1
        self.table[key] = [val, self.timer]

    def set_all(self, val):
        self.timer += 1
        self.global_val = val
        self.global_time = self.timer

    def get(self, key):
        if self.table[key][1] > self.global_time:
            return self.table[key][0]
        else:
            return self.global_val
#3
#Input: An array A of n integers.
#Output: The minimum number of elements to remove to make the array non-decreasing.
##Complexity:
#- Time Complexity: O(n^2)
# The algorithm uses nested loops to compare each element with all preceding elements.
#- Space Complexity: O(n)
#  An auxiliary DP array of size n is required to store the length of subsequences.
def min_removals(A):
    n = len(A)
    dp = [1] * n
    max_len = 0
    for i in range(n):
        for j in range(i):
            if A[j] <= A[i]:
                dp[i] = max(dp[i], dp[j] + 1)
        if dp[i] > max_len:
            max_len = dp[i]
    return n - max_len
#4
#Input: An array A of n integers, and a target value X.
#Output: The total number of continuous subarrays whose sum equals X.
#Complexity:
#- Time Complexity: O(n)
# The algorithm traverses the array once. Each hash map operation (insert/lookup)
#  takes O(1) on average.
#- Space Complexity: O(n)
# In the worst case, we store all distinct prefix sums in the hash map.
def count_subarrays_with_sum_x(A, X):
    count = 0
    current_sum = 0
    prefix_sums_map = {0: 1}
    for val in A:
        current_sum += val
        target = current_sum - X
        if target in prefix_sums_map:
            count += prefix_sums_map[target]
        prefix_sums_map[current_sum] = prefix_sums_map.get(current_sum, 0) + 1
    return count
#5
# Input:
# - N: Total number of eggs.
# - T: Number of eggs containing a toy.
# - S: Number of eggs containing a sticker.
# Output: The minimum number of eggs to guarantee at least one toy and one sticker.
def guarantee_toy_and_sticker(N, T, S):
    wait_for_toy = (N - T) + 1
    wait_for_sticker = (N - S) + 1
    return max(wait_for_toy, wait_for_sticker)