def solve(grid: list[str]) -> tuple[int, int]:
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    trees = [
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == '#'
    ]
    has_tree = [[ch == '#' for ch in row] for row in grid]

    part1 = 0
    part2_directed = 0
    num_trees = len(trees)

    for i in range(num_trees):
        r1, c1 = trees[i]
        for j in range(num_trees):
            if i == j:
                continue
            r2, c2 = trees[j]

            dr = r2 - r1
            dc = c2 - c1

            # 90-degree clockwise perpendicular vector: (dc, -dr)
            r3, c3 = r2 + dc, c2 - dr
            if not (0 <= r3 < rows and 0 <= c3 < cols and has_tree[r3][c3]):
                continue

            r4, c4 = r1 + dc, c1 - dr
            if 0 <= r4 < rows and 0 <= c4 < cols and has_tree[r4][c4]:
                part2_directed += 1
                # Directed edge pointing strictly right (dr == 0, dc > 0) identifies
                # the top edge of a grid-aligned square uniquely (counted once)
                if dr == 0 and dc > 0:
                    part1 += 1

    return part1, part2_directed // 4


if __name__ == "__main__":
    with open("input.txt") as f:
        puzzle_input = [line.strip() for line in f if line.strip()]

    p1, p2 = solve(puzzle_input)
    print(f"Part 1 (Grid-aligned): {p1}")
    print(f"Part 2 (All rotations): {p2}")
