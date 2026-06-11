"""
SOLUTION — Problem 4: Two Sum
================================
LeetCode #1 | Easy

Pattern: Hash Map Complement Lookup
Time: O(n) — single pass with O(1) hash lookups
Space: O(n)
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    # Map: value → index
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    # Problem guarantees exactly one solution, so we never reach here
    return []


# ══════════════════════════════════════════════
# TEST HARNESS
# ══════════════════════════════════════════════
def run_tests():
    test_cases = [
        (([2, 7, 11, 15], 9), [0, 1]),
        (([3, 2, 4], 6), [1, 2]),
        (([3, 3], 6), [0, 1]),
        (([1, 5, 3, 7], 8), [1, 2]),
        (([-1, -2, -3, -4, -5], -8), [2, 4]),
        (([0, 4, 3, 0], 0), [0, 3]),
    ]

    passed = 0
    for i, (input_val, expected) in enumerate(test_cases):
        result = two_sum(*input_val)
        status = "✅" if sorted(result or []) == sorted(expected) else "❌"
        if sorted(result or []) != sorted(expected):
            print(f"  {status} Test {i+1}: expected={expected} got={result}")
        else:
            print(f"  {status} Test {i+1}: target={input_val[1]} → {result}")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 2.1 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("SOLUTION — Pattern 2.1: Two Sum")
    print("=" * 50)
    run_tests()
