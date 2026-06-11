"""
SOLUTION — Problem 12: Binary Tree Level Order Traversal
==========================================================
LeetCode #102 | Medium

Pattern: BFS with Level-Size Queuing
Time: O(n) — visit every node once
Space: O(n) — queue holds at most one level (worst case n/2 for complete tree)

The key BFS trick: snapshot the queue size at each level boundary.
"""
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):
        self.val = val
        self.left = left
        self.right = right


def level_order(root: Optional[TreeNode]) -> list[list[int]]:
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)  # Snapshot: how many nodes are at this level
        level = []

        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)

            # Enqueue children (they belong to the NEXT level)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(level)

    return result


# ══════════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════════
def build_tree(values: list[Optional[int]]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()

        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


# ══════════════════════════════════════════════
# TEST HARNESS
# ══════════════════════════════════════════════
def run_tests():
    test_cases = [
        ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
        ([1], [[1]]),
        ([], []),
        ([1, 2, 3, 4, 5, 6, 7], [[1], [2, 3], [4, 5, 6, 7]]),
        ([1, 2, None, 3, None, 4, None], [[1], [2], [3], [4]]),
        ([1, None, 2, None, 3], [[1], [2], [3]]),
    ]

    passed = 0
    for i, (tree_vals, expected) in enumerate(test_cases):
        root = build_tree(tree_vals)
        result = level_order(root)
        status = "✅" if result == expected else "❌"
        if result != expected:
            print(f"  {status} Test {i+1}: expected={expected} got={result}")
        else:
            levels = len(result) if result else 0
            print(f"  {status} Test {i+1}: {len(tree_vals)} nodes → {levels} levels")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 4.3 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("SOLUTION — Pattern 4.3: Binary Tree Level Order Traversal")
    print("=" * 50)
    run_tests()
