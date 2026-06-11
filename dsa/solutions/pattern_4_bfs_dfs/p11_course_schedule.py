"""
SOLUTION — Problem 11: Course Schedule
=========================================
LeetCode #207 | Medium

Pattern: Topological Sort — Kahn's Algorithm (BFS)
Time: O(V + E)
Space: O(V + E)

This is exactly what Docker Compose, Terraform, pip, and npm do
when resolving dependency graphs. Also maps to LangGraph node ordering.
"""
from collections import deque


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    # Build adjacency list and in-degree count
    adj = [[] for _ in range(num_courses)]
    in_degree = [0] * num_courses

    for course, prereq in prerequisites:
        adj[prereq].append(course)  # prereq → course (edge direction)
        in_degree[course] += 1

    # Initialize queue with all nodes that have no dependencies (in-degree 0)
    queue = deque()
    for i in range(num_courses):
        if in_degree[i] == 0:
            queue.append(i)

    processed = 0

    while queue:
        node = queue.popleft()
        processed += 1

        # "Complete" this course — reduce in-degree of dependent courses
        for neighbor in adj[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # If we processed all courses, no cycle exists
    return processed == num_courses


# ══════════════════════════════════════════════
# TEST HARNESS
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
    print("SOLUTION — Pattern 4.2: Course Schedule (Topological Sort)")
    print("=" * 50)
    run_tests()
