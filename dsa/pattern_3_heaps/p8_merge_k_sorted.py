"""
Problem 8: Merge K Sorted Lists
==================================
LeetCode #23 | Hard

Real-World Mapping:
    Merging distributed log aggregates from K microservice instances into a
    single ordered stream. Kafka consumer groups, distributed tracing systems
    (Jaeger/Zipkin), and medical imaging DICOM sort workflows all use this
    exact pattern. This is the core of merge-sort's merge step at scale.

Pattern: Min-Heap with K pointers
Time: O(N log k) — N total elements across all lists, heap of size k
Space: O(k) — heap stores one node from each list

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""
import heapq
from typing import Optional


class ListNode:
    """Singly-linked list node."""
    def __init__(self, val: int = 0, next: Optional['ListNode'] = None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:
        vals = []
        node = self
        while node:
            vals.append(str(node.val))
            node = node.next
        return " → ".join(vals)


def merge_k_lists(lists: list[Optional[ListNode]]) -> Optional[ListNode]:
    """
    You are given an array of k linked-lists, each sorted in ascending order.
    Merge all the linked-lists into one sorted linked-list and return it.

    Examples:
        [[1,4,5],[1,3,4],[2,6]] → [1,1,2,3,4,4,5,6]
        []                      → []
        [[]]                    → []

    Hints (cover these before reading):
        1. Initialize a min-heap with the first node from each non-empty list
        2. Pop the smallest, add it to the result
        3. If the popped node has a next, push it onto the heap
        4. Use a counter as tie-breaker since ListNode isn't comparable
    """
    # ──────────────────────────────────────────
    # YOUR IMPLEMENTATION HERE
    # ──────────────────────────────────────────
    pass


# ══════════════════════════════════════════════
# HELPERS — Do not modify
# ══════════════════════════════════════════════
def build_list(vals: list[int]) -> Optional[ListNode]:
    """Build a linked list from a list of values."""
    if not vals:
        return None
    head = ListNode(vals[0])
    current = head
    for v in vals[1:]:
        current.next = ListNode(v)
        current = current.next
    return head


def list_to_array(head: Optional[ListNode]) -> list[int]:
    """Convert linked list back to array for comparison."""
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# ══════════════════════════════════════════════
# TEST HARNESS — Do not modify
# ══════════════════════════════════════════════
def run_tests():
    test_cases = [
        ([[1, 4, 5], [1, 3, 4], [2, 6]], [1, 1, 2, 3, 4, 4, 5, 6]),
        ([], []),
        ([[]], []),
        ([[1]], [1]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3, 4, 5, 6, 7, 8, 9]),
        ([[-2, -1, 0], [-3, 5], [1, 2]], [-3, -2, -1, 0, 1, 2, 5]),
        ([[1, 1, 1], [1, 1, 1]], [1, 1, 1, 1, 1, 1]),
    ]

    passed = 0
    for i, (input_lists, expected) in enumerate(test_cases):
        linked_lists = [build_list(lst) for lst in input_lists]
        result = merge_k_lists(linked_lists)
        result_arr = list_to_array(result)
        status = "✅" if result_arr == expected else "❌"
        if result_arr != expected:
            print(f"  {status} Test {i+1}: k={len(input_lists)} expected={expected} got={result_arr}")
        else:
            print(f"  {status} Test {i+1}: k={len(input_lists)} → {result_arr}")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 3.2 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("Pattern 3.2: Merge K Sorted Lists")
    print("=" * 50)
    run_tests()
