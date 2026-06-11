"""
SOLUTION — Problem 10: Number of Islands
===========================================
LeetCode #200 | Medium

Pattern: DFS Matrix Flood-Fill
Time: O(m × n) — visit every cell once
Space: O(m × n) worst case for recursion stack
"""


def num_islands(grid: list[list[str]]) -> int:
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r: int, c: int) -> None:
        # Base cases: out of bounds or water
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == "0":
            return

        # Mark as visited by sinking the land
        grid[r][c] = "0"

        # Explore all 4 directions
        dfs(r + 1, c)  # down
        dfs(r - 1, c)  # up
        dfs(r, c + 1)  # right
        dfs(r, c - 1)  # left

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                dfs(r, c)  # Sink the entire island

    return count


# ══════════════════════════════════════════════
# TEST HARNESS
# ══════════════════════════════════════════════
def _deep_copy_grid(grid: list[list[str]]) -> list[list[str]]:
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
    print("SOLUTION — Pattern 4.1: Number of Islands")
    print("=" * 50)
    run_tests()
