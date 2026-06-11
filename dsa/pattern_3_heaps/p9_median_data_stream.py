"""
Problem 9: Find Median from Data Stream
==========================================
LeetCode #295 | Hard

Real-World Mapping:
    Real-time percentile calculation for monitoring dashboards. When 4D Medical
    processes diagnostic imaging results, they need running median latency
    metrics to detect performance degradation. This dual-heap pattern is also
    used in SLA monitoring (p50/p99 latency tracking) and financial tick data.

Pattern: Dual Heap — Max-Heap (lower half) + Min-Heap (upper half)
Time: O(log n) per addNum, O(1) per findMedian
Space: O(n) — storing all elements across two heaps

Instructions:
    Implement the class below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""
import heapq


class MedianFinder:
    """
    The MedianFinder class supports two operations:
    - addNum(num): adds a number to the data stream
    - findMedian(): returns the median of all numbers added so far

    The median is the middle value in an ordered integer list. If the size
    is even, the median is the average of the two middle values.

    Examples:
        addNum(1), addNum(2) → findMedian() = 1.5
        addNum(3) → findMedian() = 2.0

    Hints (cover these before reading):
        1. Maintain TWO heaps:
           - max_heap (inverted): stores the SMALLER half of numbers
           - min_heap: stores the LARGER half of numbers
        2. Invariant: len(max_heap) == len(min_heap) OR len(max_heap) == len(min_heap) + 1
        3. Median is either top of max_heap (odd total) or average of both tops (even)
        4. Python only has min-heaps, so negate values for the max-heap
        5. After each insertion, rebalance if the size invariant is violated

    The Key Insight:
        By keeping the smaller half in a max-heap and larger half in a min-heap,
        the median is always at the top of one or both heaps → O(1) access.
    """

    def __init__(self):
        # ──────────────────────────────────────────
        # YOUR INITIALIZATION HERE
        # ──────────────────────────────────────────
        pass

    def addNum(self, num: int) -> None:
        # ──────────────────────────────────────────
        # YOUR IMPLEMENTATION HERE
        # ──────────────────────────────────────────
        pass

    def findMedian(self) -> float:
        # ──────────────────────────────────────────
        # YOUR IMPLEMENTATION HERE
        # ──────────────────────────────────────────
        pass


# ══════════════════════════════════════════════
# TEST HARNESS — Do not modify
# ══════════════════════════════════════════════
def run_tests():
    test_cases = [
        # (operations, args, expected_medians_after_each_find)
        (
            ["addNum", "addNum", "findMedian", "addNum", "findMedian"],
            [[1], [2], [], [3], []],
            [None, None, 1.5, None, 2.0],
        ),
        (
            ["addNum", "findMedian"],
            [[1], []],
            [None, 1.0],
        ),
        (
            ["addNum", "addNum", "addNum", "addNum", "findMedian"],
            [[1], [2], [3], [4], []],
            [None, None, None, None, 2.5],
        ),
        (
            ["addNum", "addNum", "findMedian", "addNum", "findMedian", "addNum", "findMedian"],
            [[6], [10], [], [2], [], [6], []],
            [None, None, 8.0, None, 6.0, None, 6.0],
        ),
        (
            ["addNum", "addNum", "addNum", "findMedian", "addNum", "findMedian"],
            [[-1], [-2], [-3], [], [-4], []],
            [None, None, None, -2.0, None, -2.5],
        ),
    ]

    passed = 0
    total = len(test_cases)

    for t, (ops, args, expected) in enumerate(test_cases):
        mf = MedianFinder()
        test_passed = True

        for op, arg, exp in zip(ops, args, expected):
            if op == "addNum":
                mf.addNum(arg[0])
            elif op == "findMedian":
                result = mf.findMedian()
                if result is None or abs(result - exp) > 1e-5:
                    print(f"  ❌ Test {t+1}: findMedian() expected={exp} got={result}")
                    test_passed = False
                    break

        if test_passed:
            print(f"  ✅ Test {t+1}: all operations correct")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{total} passed")
    if passed == total:
        print("🔥 ALL TESTS PASSED — Pattern 3.3 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("Pattern 3.3: Find Median from Data Stream")
    print("=" * 50)
    run_tests()
