"""
Problem 6: Subarray Sum Equals K
==================================
LeetCode #560 | Medium

Real-World Mapping:
    Finding all time windows in a monitoring log where cumulative resource
    consumption equals a specific quota. This is exactly how billing systems
    detect usage tiers — prefix sums over event streams with hash-tracked
    boundaries. Also used in database query optimization for range scans.

Pattern: Prefix Sum + Hash Map
Time: O(n) — single pass, O(1) hash operations
Space: O(n) — hash map storing prefix sum frequencies

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""


def subarray_sum(nums: list[int], k: int) -> int:
    """
    Given an array of integers nums and an integer k, return the total number
    of subarrays whose sum equals to k.

    A subarray is a contiguous non-empty sequence of elements within an array.

    Examples:
        nums=[1,1,1], k=2         → 2  (subarrays [1,1] at indices 0-1 and 1-2)
        nums=[1,2,3], k=3         → 2  (subarrays [1,2] and [3])
        nums=[1,-1,0], k=0        → 3  ([1,-1], [-1,0], [1,-1,0])

    Hints (cover these before reading):
        1. prefix_sum[j] - prefix_sum[i] = sum of subarray from i+1 to j
        2. If prefix_sum[j] - k exists in our hash map, we found a valid subarray
        3. Store FREQUENCY of each prefix sum (not just existence)
        4. Initialize hash map with {0: 1} to handle subarrays starting from index 0

    Key Insight:
        We want: prefix_sum[j] - prefix_sum[i] = k
        Rearranged: prefix_sum[j] - k = prefix_sum[i]
        So for each j, we check: how many times have we seen prefix_sum[j] - k before?
    """
    # ──────────────────────────────────────────
    # YOUR IMPLEMENTATION HERE
    # ──────────────────────────────────────────
    pass


# ══════════════════════════════════════════════
# TEST HARNESS — Do not modify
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
    print("Pattern 2.3: Subarray Sum Equals K")
    print("=" * 50)
    run_tests()
