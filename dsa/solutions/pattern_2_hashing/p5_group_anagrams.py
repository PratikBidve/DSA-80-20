"""
SOLUTION — Problem 5: Group Anagrams
=======================================
LeetCode #49 | Medium

Pattern: Hash Map with Derived Key (frequency tuple)
Time: O(n × k) where n = number of strings, k = max string length
Space: O(n × k)

Note: Using a frequency-count tuple as the key is O(n×k).
      Using sorted() as the key is O(n × k log k) — also acceptable.
      Both shown below; the frequency approach is optimal.
"""
from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    # Approach: frequency-count tuple as hash key — O(n × k)
    groups = defaultdict(list)

    for s in strs:
        # Build a 26-element frequency count (a=0, b=1, ..., z=25)
        count = [0] * 26
        for ch in s:
            count[ord(ch) - ord("a")] += 1

        # Tuple is hashable → use as dict key
        groups[tuple(count)].append(s)

    return list(groups.values())


def group_anagrams_sorted_key(strs: list[str]) -> list[list[str]]:
    """Alternative: sorted string as key — O(n × k log k), simpler to write."""
    groups = defaultdict(list)
    for s in strs:
        key = "".join(sorted(s))
        groups[key].append(s)
    return list(groups.values())


# ══════════════════════════════════════════════
# TEST HARNESS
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
    print("SOLUTION — Pattern 2.2: Group Anagrams")
    print("=" * 50)
    run_tests()
