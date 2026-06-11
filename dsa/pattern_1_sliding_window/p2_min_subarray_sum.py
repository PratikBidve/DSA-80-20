"""
Problem 2: Minimum Size Subarray Sum
======================================
LeetCode #209 | Medium

Real-World Mapping:
    Finding the shortest burst of network traffic that exceeds a threshold.
    Monitoring systems use this exact pattern to trigger alerts when cumulative
    metrics in a sliding window exceed SLA limits.

Pattern: Sliding Window (expandable/contractable)
Time: O(n) — each element is added and removed from the window at most once
Space: O(1) — only tracking sum and pointers

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""


def min_subarray_len(target: int, nums: list[int]) -> int:
    """
    Given an array of positive integers nums and a positive integer target,
    return the minimal length of a subarray whose sum is greater than or
    equal to target. If there is no such subarray, return 0.

    Examples:
        target=7, nums=[2,3,1,2,4,3] → 2  (subarray [4,3])
        target=4, nums=[1,4,4]       → 1  (subarray [4])
        target=11, nums=[1,1,1,1,1,1,1,1] → 0

    Hints (cover these before reading):
        1. Start with both pointers at index 0
        2. Expand right to grow the sum
        3. Once sum >= target, shrink from left to find minimum length
        4. Track the minimum window size seen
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
        ((7, [2, 3, 1, 2, 4, 3]), 2),
        ((4, [1, 4, 4]), 1),
        ((11, [1, 1, 1, 1, 1, 1, 1, 1]), 0),
        ((15, [1, 2, 3, 4, 5]), 5),
        ((5, [2, 3, 1, 1, 1, 1, 1]), 2),
        ((3, [1, 1]), 0),
        ((7, [7]), 1),
        ((100, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]), 10),
    ]

    passed = 0
    for i, (input_val, expected) in enumerate(test_cases):
        result = min_subarray_len(*input_val)
        status = "✅" if result == expected else "❌"
        if result != expected:
            print(f"  {status} Test {i+1}: target={input_val[0]} expected={expected} got={result}")
        else:
            print(f"  {status} Test {i+1}: target={input_val[0]} → {result}")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 1.2 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("Pattern 1.2: Minimum Size Subarray Sum")
    print("=" * 50)
    run_tests()
