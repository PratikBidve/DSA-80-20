"""
SOLUTION — Problem 3: Container With Most Water
==================================================
LeetCode #11 | Medium

Pattern: Two Pointers (boundary convergence)
Time: O(n) — single pass with converging pointers
Space: O(1)
"""


def max_area(height: list[int]) -> int:
    left = 0
    right = len(height) - 1
    max_water = 0

    while left < right:
        # Area = width × min(height_left, height_right)
        width = right - left
        h = min(height[left], height[right])
        max_water = max(max_water, width * h)

        # Move the shorter pointer inward.
        # Why? Moving the taller pointer can never increase area:
        #   - width decreases by 1
        #   - height is bounded by min(), which stays the same or decreases
        # Moving the shorter pointer CAN increase area if we find a taller line.
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_water


# ══════════════════════════════════════════════
# TEST HARNESS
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
    print("SOLUTION — Pattern 1.3: Container With Most Water")
    print("=" * 50)
    run_tests()
