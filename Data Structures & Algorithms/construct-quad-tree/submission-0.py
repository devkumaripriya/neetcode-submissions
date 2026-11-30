class Solution:
    def construct(self, grid):

        def solve(r, c, size):

            first = grid[r][c]
            same = True

            # Check whether all values are same
            for i in range(r, r + size):
                for j in range(c, c + size):
                    if grid[i][j] != first:
                        same = False
                        break
                if not same:
                    break

            # If all values are same
            if same:
                return Node(first == 1, True)

            half = size // 2

            # Divide into four parts
            topLeft = solve(r, c, half)
            topRight = solve(r, c + half, half)
            bottomLeft = solve(r + half, c, half)
            bottomRight = solve(r + half, c + half, half)

            return Node(
                True,
                False,
                topLeft,
                topRight,
                bottomLeft,
                bottomRight
            )

        return solve(0, 0, len(grid))