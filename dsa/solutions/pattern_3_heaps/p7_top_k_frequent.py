"""
SOLUTION — Problem 7: Top K Frequent Elements
================================================
LeetCode #347 | Medium

Pattern: Hash Map (frequency count) + Min-Heap of size K
Time: O(n log k)
Space: O(n + k)

Also includes O(n) Bucket Sort solution as bonus.
"""
import heapq
from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """Min-heap approach — O(n log k)"""
    freq = Counter(nums)

    # Min-heap of size k: stores (frequency, number) pairs
    # When heap exceeds k, we pop the smallest frequency
    # What remains are the k largest frequencies
    min_heap = []

    for num, count in freq.items():
        heapq.heappush(min_heap, (count, num))
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return [num for count, num in min_heap]


def top_k_frequent_bucket_sort(nums: list[int], k: int) -> list[int]:
    """Bucket sort approach — O(n), optimal time complexity.

    Create buckets indexed by frequency. Bucket[i] = list of numbers
    that appear exactly i times. Iterate from highest bucket down.
    """
    freq = Counter(nums)

    # Buckets: index = frequency, value = list of numbers with that frequency
    # Max possible frequency = len(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for num, count in freq.items():
        buckets[count].append(num)

    # Collect from highest frequency bucket down
    result = []
    for i in range(len(buckets) - 1, 0, -1):
        for num in buckets[i]:
            result.append(num)
            if len(result) == k:
                return result

    return result


# ══════════════════════════════════════════════
# TEST HARNESS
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
    print("SOLUTION — Pattern 3.1: Top K Frequent Elements")
    print("=" * 50)
    run_tests()
