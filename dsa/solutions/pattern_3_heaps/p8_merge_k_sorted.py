"""
SOLUTION — Problem 8: Merge K Sorted Lists
=============================================
LeetCode #23 | Hard

Pattern: Min-Heap with K pointers
Time: O(N log k) — N total elements, heap of size k
Space: O(k)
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
    # Min-heap stores (value, tie_breaker_index, node)
    # The tie-breaker prevents comparing ListNode objects when values are equal
    heap = []
    for i, head in enumerate(lists):
        if head:
            heapq.heappush(heap, (head.val, i, head))

    dummy = ListNode(0)
    current = dummy
    counter = len(lists)  # Unique tie-breaker counter

    while heap:
        val, _, node = heapq.heappop(heap)
        current.next = node
        current = current.next

        if node.next:
            counter += 1
            heapq.heappush(heap, (node.next.val, counter, node.next))

    return dummy.next


# ══════════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════════
def build_list(vals: list[int]) -> Optional[ListNode]:
    if not vals:
        return None
    head = ListNode(vals[0])
    current = head
    for v in vals[1:]:
        current.next = ListNode(v)
        current = current.next
    return head


def list_to_array(head: Optional[ListNode]) -> list[int]:
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# ══════════════════════════════════════════════
# TEST HARNESS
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
    print("SOLUTION — Pattern 3.2: Merge K Sorted Lists")
    print("=" * 50)
    run_tests()
