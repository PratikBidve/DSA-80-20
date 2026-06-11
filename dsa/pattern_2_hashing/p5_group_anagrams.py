"""
Problem 5: Group Anagrams
===========================
LeetCode #49 | Medium

Real-World Mapping:
    Data deduplication and grouping in ETL pipelines. When ingesting medical
    records from multiple sources, you need to group equivalent entries that
    may have different orderings (e.g., "lab_test_blood" vs "blood_lab_test").
    The key insight: using a canonical form as a hash key.

Pattern: Hash Map with Derived Key (frequency array or sorted string)
Time: O(n * k log k) with sorting, or O(n * k) with frequency counting
      where n = number of strings, k = max string length
Space: O(n * k) — storing all strings in groups

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """
    Given an array of strings strs, group the anagrams together.
    You can return the answer in any order.

    An anagram is a word formed by rearranging the letters of another word,
    using all the original letters exactly once.

    Examples:
        ["eat","tea","tan","ate","nat","bat"] → [["bat"],["nat","tan"],["ate","eat","tea"]]
        [""]                                  → [[""]]
        ["a"]                                 → [["a"]]

    Hints (cover these before reading):
        1. Two strings are anagrams if they have the same character frequency
        2. Use sorted(string) as the hash key, OR
        3. Use a tuple of 26 character counts as the key (faster, O(k) vs O(k log k))
        4. defaultdict(list) is your friend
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
        (
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]],
        ),
        ([""], [[""]]),
        (["a"], [["a"]]),
        (["ab", "ba", "abc", "cba", "bac", "xy", "yx"], [["ab", "ba"], ["abc", "bac", "cba"], ["xy", "yx"]]),
        (["", ""], [["", ""]]),
    ]

    passed = 0
    for i, (input_val, expected) in enumerate(test_cases):
        result = group_anagrams(input_val)
        # Normalize: sort each group, then sort list of groups for comparison
        if result is not None:
            result_normalized = sorted([sorted(g) for g in result])
        else:
            result_normalized = None
        expected_normalized = sorted([sorted(g) for g in expected])

        status = "✅" if result_normalized == expected_normalized else "❌"
        if result_normalized != expected_normalized:
            print(f"  {status} Test {i+1}: expected groups={len(expected)} got={result}")
        else:
            print(f"  {status} Test {i+1}: {len(input_val)} strings → {len(result)} groups")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 2.2 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("Pattern 2.2: Group Anagrams")
    print("=" * 50)
    run_tests()
