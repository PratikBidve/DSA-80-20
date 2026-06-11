"""
Problem 3: Container With Most Water
======================================
LeetCode #11 | Medium

Real-World Mapping:
    Resource allocation optimization — finding the maximum throughput window
    between two capacity-limited endpoints. Think: given a set of server nodes
    with varying capacity, which pair maximizes data transfer bandwidth?

Pattern: Two Pointers (boundary convergence)
Time: O(n) — single pass with converging pointers
Space: O(1)

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""


def max_area(height: list[int]) -> int:
    """
    Given n non-negative integers a1, a2, ..., an where each represents
    a point at coordinate (i, ai). n vertical lines are drawn such that
    the two endpoints of the line i are at (i, 0) and (i, ai).

    Find two lines that together with the x-axis form a container that
    holds the most water.

    Examples:
        [1,8,6,2,5,4,8,3,7] → 49  (between index 1 and 8)
        [1,1]                → 1
        [4,3,2,1,4]          → 16
        [1,2,1]              → 2

    Hints (cover these before reading):
        1. Area = min(height[left], height[right]) * (right - left)
        2. Start with widest container (left=0, right=n-1)
        3. Move the pointer with the SHORTER line inward
        4. Why? Moving the taller line can never increase area (width decreases,
           and height is bounded by the shorter line which stays the same)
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
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
        ([1, 1], 1),
        ([4, 3, 2, 1, 4], 16),
        ([1, 2, 1], 2),
        ([1, 2, 4, 3], 4),
        ([2, 3, 4, 5, 18, 17, 6], 17),
        ([1, 8, 6, 2, 5, 4, 8, 25, 7], 49),
        ([1, 1000, 1000, 1], 1000),
    ]

    passed = 0
    for i, (input_val, expected) in enumerate(test_cases):
        result = max_area(input_val)
        status = "✅" if result == expected else "❌"
        if result != expected:
            print(f"  {status} Test {i+1}: expected={expected} got={result}")
        else:
            print(f"  {status} Test {i+1}: → {result}")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 1.3 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("Pattern 1.3: Container With Most Water")
    print("=" * 50)
    run_tests()
