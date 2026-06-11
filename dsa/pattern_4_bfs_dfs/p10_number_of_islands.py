"""
Problem 10: Number of Islands
================================
LeetCode #200 | Medium

Real-World Mapping:
    Connected component detection in infrastructure monitoring — identifying
    clusters of related failures in a distributed system. In medical imaging,
    this exact algorithm segments regions of interest in scan data (tumors,
    anatomical structures). Also used for network partition detection.

Pattern: DFS / BFS Matrix Flood-Fill
Time: O(m * n) — visit every cell once
Space: O(m * n) worst case for DFS call stack (or BFS queue)

Instructions:
    Implement the function below. Run this file to validate against test cases.
    Solve in your Ghostty terminal with ZERO AI assistance.
"""


def num_islands(grid: list[list[str]]) -> int:
    """
    Given an m x n 2D binary grid which represents a map of '1's (land)
    and '0's (water), return the number of islands.

    An island is surrounded by water and is formed by connecting adjacent
    lands horizontally or vertically.

    Examples:
        [["1","1","1","1","0"],
         ["1","1","0","1","0"],
         ["1","1","0","0","0"],
         ["0","0","0","0","0"]] → 1

        [["1","1","0","0","0"],
         ["1","1","0","0","0"],
         ["0","0","1","0","0"],
         ["0","0","0","1","1"]] → 3

    Hints (cover these before reading):
        1. Iterate through every cell in the grid
        2. When you find a '1', increment island count and DFS/BFS to mark
           all connected '1's as visited (change to '0' or use a visited set)
        3. DFS: explore all 4 directions (up, down, left, right) recursively
        4. Base cases: out of bounds, water ('0'), or already visited
    """
    # ──────────────────────────────────────────
    # YOUR IMPLEMENTATION HERE
    # ──────────────────────────────────────────
    pass


# ══════════════════════════════════════════════
# TEST HARNESS — Do not modify
# ══════════════════════════════════════════════
def _deep_copy_grid(grid: list[list[str]]) -> list[list[str]]:
    """Deep copy the grid since the solution may modify it in-place."""
    return [row[:] for row in grid]


def run_tests():
    test_cases = [
        (
            [["1", "1", "1", "1", "0"],
             ["1", "1", "0", "1", "0"],
             ["1", "1", "0", "0", "0"],
             ["0", "0", "0", "0", "0"]],
            1,
        ),
        (
            [["1", "1", "0", "0", "0"],
             ["1", "1", "0", "0", "0"],
             ["0", "0", "1", "0", "0"],
             ["0", "0", "0", "1", "1"]],
            3,
        ),
        ([["0"]], 0),
        ([["1"]], 1),
        (
            [["1", "0", "1", "0", "1"],
             ["0", "1", "0", "1", "0"],
             ["1", "0", "1", "0", "1"]],
            8,
        ),
        (
            [["1", "1", "1"],
             ["0", "1", "0"],
             ["1", "1", "1"]],
            1,
        ),
        ([], 0),
    ]

    passed = 0
    for i, (grid, expected) in enumerate(test_cases):
        grid_copy = _deep_copy_grid(grid) if grid else []
        result = num_islands(grid_copy)
        status = "✅" if result == expected else "❌"
        rows = len(grid)
        cols = len(grid[0]) if grid else 0
        if result != expected:
            print(f"  {status} Test {i+1}: {rows}x{cols} grid expected={expected} got={result}")
        else:
            print(f"  {status} Test {i+1}: {rows}x{cols} grid → {result} islands")
            passed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(test_cases)} passed")
    if passed == len(test_cases):
        print("🔥 ALL TESTS PASSED — Pattern 4.1 LOCKED IN")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("Pattern 4.1: Number of Islands")
    print("=" * 50)
    run_tests()
