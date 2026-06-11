"""
SOLUTION — Problem 6: Subarray Sum Equals K
==============================================
LeetCode #560 | Medium

Pattern: Prefix Sum + Hash Map
Time: O(n) — single pass
Space: O(n)

Key Insight:
    prefix_sum[j] - prefix_sum[i] = sum of subarray(i+1 ... j)
    We want this to equal k, so: prefix_sum[j] - k = prefix_sum[i]
    For each j, count how many times (prefix_sum[j] - k) appeared before.
"""


def subarray_sum(nums: list[int], k: int) -> int:
    # Map: prefix_sum_value → frequency of occurrence
    prefix_counts = {0: 1}  # Base case: empty prefix has sum 0
    current_sum = 0
    count = 0

    for num in nums:
        current_sum += num

        # How many previous prefix sums equal (current_sum - k)?
        # Each one represents a valid subarray ending here.
        complement = current_sum - k
        if complement in prefix_counts:
            count += prefix_counts[complement]

        # Record this prefix sum
        prefix_counts[current_sum] = prefix_counts.get(current_sum, 0) + 1

    return count


# ══════════════════════════════════════════════
# TEST HARNESS
# ══════════════════════════════════════════════
def run_tests():
    test_cases = [
        (([1, 1, 1], 2), 2),
        (([1, 2, 3], 3), 2),
        (([1, -1, 0], 0), 3),
        (([1], 1), 1),
        (([1], 0), 0),
        (([0, 0, 0, 0, 0], 0), 15),
        (([-1, -1, 1], 0), 1),
        (([1, 2, 1, 2, 1], 3), 4),
        (([28, 54, 7, -70, 22, 65, -6], 100), 1),
    ]

    passed = 0
    for i, (input_val, expected) in enumerate(test_cases):
        result = subarray_sum(*input_val)
        status = "✅" if result == expected else "❌"
        if result != expected:
            print(f"  {status} Test {i+1}: k={input_val[1]} expected={expected} got={result}")
        else:
            print(f"  {status} Test {i+1}: k={input_val[1]} → {result}")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 2.3 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("SOLUTION — Pattern 2.3: Subarray Sum Equals K")
    print("=" * 50)
    run_tests()
