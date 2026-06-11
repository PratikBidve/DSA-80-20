"""
SOLUTION — Problem 2: Minimum Size Subarray Sum
==================================================
LeetCode #209 | Medium

Pattern: Sliding Window (expandable/contractable)
Time: O(n) — each element added and removed at most once
Space: O(1)
"""


def min_subarray_len(target: int, nums: list[int]) -> int:
    left = 0
    current_sum = 0
    min_len = float("inf")

    for right in range(len(nums)):
        current_sum += nums[right]

        # Contract window from left while sum >= target
        while current_sum >= target:
            min_len = min(min_len, right - left + 1)
            current_sum -= nums[left]
            left += 1

    return min_len if min_len != float("inf") else 0


# ══════════════════════════════════════════════
# TEST HARNESS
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
    print("SOLUTION — Pattern 1.2: Minimum Size Subarray Sum")
    print("=" * 50)
    run_tests()
