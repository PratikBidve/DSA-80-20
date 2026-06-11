"""
Problem 11: Course Schedule
==============================
LeetCode #207 | Medium

Real-World Mapping:
    Dependency resolution and cycle detection in build systems, CI/CD pipelines,
    and microservice startup ordering. This is EXACTLY what Docker Compose,
    Terraform, and package managers (pip, npm) do when resolving dependency
    graphs. Also maps to LangGraph node execution ordering in agentic workflows.

Pattern: Topological Sort (Kahn's Algorithm — BFS) / DFS Cycle Detection
Time: O(V + E) — vertices + edges
Space: O(V + E) — adjacency list + in-degree array

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""
from collections import deque


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    """
    There are numCourses courses labeled from 0 to numCourses - 1.
    You are given an array prerequisites where prerequisites[i] = [ai, bi]
    indicates that you must take course bi before course ai.

    Return true if you can finish all courses. Return false if there is a cycle.

    Examples:
        numCourses=2, prerequisites=[[1,0]]       → True  (take 0, then 1)
        numCourses=2, prerequisites=[[1,0],[0,1]]  → False (cycle: 0→1→0)

    Approach: Kahn's Algorithm (BFS Topological Sort)
        1. Build adjacency list and in-degree count for each node
        2. Add all nodes with in-degree 0 to a queue (no dependencies)
        3. Process queue: for each node, decrement in-degree of neighbors
        4. If a neighbor's in-degree becomes 0, add to queue
        5. If processed count == numCourses, no cycle exists

    Why Kahn's over DFS?
        - More intuitive for interview explanation
        - Naturally produces a topological ordering (useful for follow-ups)
        - Easier to reason about correctness

    Hints (cover these before reading):
        1. If the graph has a cycle, some nodes will never reach in-degree 0
        2. Count how many nodes you process — if < numCourses, there's a cycle
        3. The adjacency list should map prerequisite → courses that depend on it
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
        ((2, [[1, 0]]), True),
        ((2, [[1, 0], [0, 1]]), False),
        ((1, []), True),
        ((3, [[1, 0], [2, 1]]), True),
        ((3, [[0, 1], [1, 2], [2, 0]]), False),
        ((4, [[1, 0], [2, 0], [3, 1], [3, 2]]), True),
        ((5, [[1, 0], [2, 1], [3, 2], [4, 3], [0, 4]]), False),
        ((7, [[1, 0], [2, 1], [3, 2], [4, 3], [5, 4], [6, 5]]), True),
    ]

    passed = 0
    for i, (input_val, expected) in enumerate(test_cases):
        result = can_finish(*input_val)
        status = "✅" if result == expected else "❌"
        if result != expected:
            print(f"  {status} Test {i+1}: n={input_val[0]} expected={expected} got={result}")
        else:
            print(f"  {status} Test {i+1}: n={input_val[0]}, edges={len(input_val[1])} → {result}")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 4.2 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("Pattern 4.2: Course Schedule (Topological Sort / Cycle Detection)")
    print("=" * 50)
    run_tests()
