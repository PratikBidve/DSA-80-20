"""
Problem 1: Longest Substring Without Repeating Characters
==========================================================
LeetCode #3 | Medium

Real-World Mapping:
    Processing streaming telemetry data where you need to find the longest
    contiguous sequence of unique sensor readings. Directly maps to how
    a rate limiter tracks unique request signatures in a sliding window.

Pattern: Sliding Window + Hash Set
Time: O(n) — each character enters and exits the window at most once
Space: O(min(n, charset_size)) — hash set bounded by alphabet size

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""


def length_of_longest_substring(s: str) -> int:
    char_set = set()
    left = 0
    longest_string = 0

    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        char_set.add(s[right])
        longest_string = max(longest_string, right - left + 1)

    return longest_string
    

# ══════════════════════════════════════════════
# TEST HARNESS — Do not modify
# ══════════════════════════════════════════════
def run_tests():
    test_cases = [
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        ("", 0),
        (" ", 1),
        ("au", 2),
        ("dvdf", 3),
        ("abcdefghijklmnopqrstuvwxyz", 26),
        ("aab", 2),
        ("tmmzuxt", 5),
    ]

    passed = 0
    for i, (input_val, expected) in enumerate(test_cases):
        result = length_of_longest_substring(input_val)
        status = "✅" if result == expected else "❌"
        if result != expected:
            print(f"  {status} Test {i+1}: input={input_val!r} expected={expected} got={result}")
        else:
            print(f"  {status} Test {i+1}: input={input_val!r} → {result}")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 1.1 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("Pattern 1.1: Longest Substring Without Repeating Characters")
    print("=" * 50)
    run_tests()
