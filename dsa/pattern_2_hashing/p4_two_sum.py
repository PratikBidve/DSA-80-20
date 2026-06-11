"""
Problem 4: Two Sum
===================
LeetCode #1 | Easy

Real-World Mapping:
    The baseline O(1) lookup mechanic. Every caching layer, session store,
    and deduplication check in production systems relies on this exact
    hash-map complement pattern. This is the atomic unit of hashing.

Pattern: Hash Map Complement Lookup
Time: O(n) — single pass with O(1) hash lookups
Space: O(n) — hash map stores seen values

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    """
    Given an array of integers nums and an integer target, return indices
    of the two numbers such that they add up to target.

    You may assume that each input has exactly one solution, and you
    may not use the same element twice.

    Examples:
        nums=[2,7,11,15], target=9  → [0,1]
        nums=[3,2,4],     target=6  → [1,2]
        nums=[3,3],       target=6  → [0,1]

    Hints (cover these before reading):
        1. For each number, compute its complement: target - num
        2. Check if the complement exists in a hash map
        3. If yes, return both indices. If no, store current num → index.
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
        # Sort both for comparison since order doesn't matter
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
    print("Pattern 2.1: Two Sum")
    print("=" * 50)
    run_tests()
