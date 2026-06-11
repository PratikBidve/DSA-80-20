"""
SOLUTION — Problem 9: Find Median from Data Stream
=====================================================
LeetCode #295 | Hard

Pattern: Dual Heap — Max-Heap (lower half) + Min-Heap (upper half)
Time: O(log n) per addNum, O(1) per findMedian
Space: O(n)

Visualization:
    max_heap (negated)    min_heap
    ┌──────────────┐    ┌──────────────┐
    │  LOWER half  │    │  UPPER half  │
    │  top = max   │    │  top = min   │
    └──────────────┘    └──────────────┘
         ↑ median is here (or average of both tops)

Invariant: len(max_heap) == len(min_heap) OR len(max_heap) == len(min_heap) + 1
"""
import heapq


class MedianFinder:
    def __init__(self):
        # max_heap: stores the SMALLER half (negate values since Python has min-heap only)
        self.max_heap = []  # negated values
        # min_heap: stores the LARGER half
        self.min_heap = []

    def addNum(self, num: int) -> None:
        # Step 1: Always add to max_heap first (negate for max-heap behavior)
        heapq.heappush(self.max_heap, -num)

        # Step 2: Ensure max_heap's top <= min_heap's top
        # (i.e., all elements in lower half are ≤ all elements in upper half)
        if self.min_heap and (-self.max_heap[0] > self.min_heap[0]):
            val = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, val)

        # Step 3: Rebalance sizes — max_heap can have at most 1 more element
        if len(self.max_heap) > len(self.min_heap) + 1:
            val = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, val)
        elif len(self.min_heap) > len(self.max_heap):
            val = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -val)

    def findMedian(self) -> float:
        if len(self.max_heap) > len(self.min_heap):
            # Odd total count — median is the top of max_heap
            return float(-self.max_heap[0])
        else:
            # Even total count — median is average of both tops
            return (-self.max_heap[0] + self.min_heap[0]) / 2.0


# ══════════════════════════════════════════════
# TEST HARNESS
# ══════════════════════════════════════════════
def run_tests():
    test_cases = [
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
    print("SOLUTION — Pattern 3.3: Find Median from Data Stream")
    print("=" * 50)
    run_tests()
