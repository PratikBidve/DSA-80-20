"""
Problem 7: Top K Frequent Elements
=====================================
LeetCode #347 | Medium

Real-World Mapping:
    Finding the top K most accessed API endpoints for rate-limit tuning,
    identifying the most common error codes in a log aggregation pipeline,
    or surfacing the most requested medical imaging studies in a dashboard.
    This is the exact pattern Celery uses for priority task scheduling.

Pattern: Hash Map (frequency count) + Min-Heap of size K
Time: O(n log k) — n elements, maintaining a heap of size k
Space: O(n + k) — frequency map + heap

Alternative: O(n) with Bucket Sort — bonus if you can implement both.

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""
import heapq


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """
    Given an integer array nums and an integer k, return the k most
    frequent elements. You may return the answer in any order.

    Examples:
        nums=[1,1,1,2,2,3], k=2 → [1,2]
        nums=[1], k=1            → [1]
        nums=[4,1,-1,2,-1,2,3], k=2 → [-1,2]

    Hints (cover these before reading):
        1. First pass: build frequency map with Counter or dict
        2. Use a min-heap of size k: push (freq, num) pairs
        3. If heap size exceeds k, pop the smallest frequency
        4. What remains in the heap are the k most frequent elements

    Bonus Challenge:
        Can you solve this in O(n) using bucket sort?
        (Create buckets indexed by frequency, iterate from highest)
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
        (([1, 1, 1, 2, 2, 3], 2), {1, 2}),
        (([1], 1), {1}),
        (([4, 1, -1, 2, -1, 2, 3], 2), {-1, 2}),
        (([1, 2], 2), {1, 2}),
        (([3, 3, 3, 3, 1, 1, 2, 2, 2], 1), {3}),
        (([5, 5, 5, 5, 1, 1, 1, 2, 2, 3], 3), {5, 1, 2}),
    ]

    passed = 0
    for i, (input_val, expected_set) in enumerate(test_cases):
        result = top_k_frequent(*input_val)
        result_set = set(result) if result else set()
        status = "✅" if result_set == expected_set else "❌"
        if result_set != expected_set:
            print(f"  {status} Test {i+1}: k={input_val[1]} expected={expected_set} got={result_set}")
        else:
            print(f"  {status} Test {i+1}: k={input_val[1]} → {sorted(result_set)}")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 3.1 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("Pattern 3.1: Top K Frequent Elements")
    print("=" * 50)
    run_tests()
