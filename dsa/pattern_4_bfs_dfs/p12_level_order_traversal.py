"""
Problem 12: Binary Tree Level Order Traversal
================================================
LeetCode #102 | Medium

Real-World Mapping:
    Processing hierarchical data structures level-by-level: organizational
    charts, file system directory trees, DOM rendering, and microservice
    dependency layers. In medical imaging, DICOM hierarchies (Patient →
    Study → Series → Instance) are traversed exactly this way.

Pattern: BFS with Level-Size Queuing
Time: O(n) — visit every node once
Space: O(n) — queue holds at most one level of nodes (worst case n/2 for complete tree)

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""
from collections import deque
from typing import Optional


class TreeNode:
    """Binary tree node."""
    def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):
        self.val = val
        self.left = left
        self.right = right


def level_order(root: Optional[TreeNode]) -> list[list[int]]:
    """
    Given the root of a binary tree, return the level order traversal
    of its nodes' values (i.e., from left to right, level by level).

    Examples:
        Tree:     3
                 / \\
                9  20
                  /  \\
                 15   7
        Output: [[3],[9,20],[15,7]]

        Tree: [1]  → [[1]]
        Tree: []   → []

    Hints (cover these before reading):
        1. Use a queue (deque) initialized with the root node
        2. For each level: record the current queue size (level_size)
        3. Process exactly level_size nodes, adding their children to the queue
        4. After processing level_size nodes, all remaining queue items are the next level
        5. This is the key BFS trick: snapshot the queue size at each level boundary

    Why this over DFS?
        - BFS naturally processes level-by-level
        - DFS would need a depth parameter and result array indexed by depth
        - BFS queue memory = O(width), DFS stack = O(height) — trade-off depends on tree shape
    """
    # ──────────────────────────────────────────
    # YOUR IMPLEMENTATION HERE
    # ──────────────────────────────────────────
    pass


# ══════════════════════════════════════════════
# HELPERS — Do not modify
# ══════════════════════════════════════════════
def build_tree(values: list[Optional[int]]) -> Optional[TreeNode]:
    """Build a binary tree from level-order list representation."""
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
# TEST HARNESS — Do not modify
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
    print("Pattern 4.3: Binary Tree Level Order Traversal")
    print("=" * 50)
    run_tests()
