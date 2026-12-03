class Board:
    def __init__(self, size=9):
        self.size = size
        # self.grid = [[0] * size for _ in range(size)]
        self.grid = [
            [0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [-1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [-1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, 0, -1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, -1, -1, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, 0, -1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [-1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [-1, 0, 0, -1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, -1, 0, 0, 0, -1, -1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]

    def get(self, x, y):
        return self.grid[x][y]

    def set(self, x, y, who):
        self.grid[x][y] = who

    def in_bounds(self, x, y):
        return 0 <= x < self.size and 0 <= y < self.size

    def neighbors(self, x, y):
        for nx, ny in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            _x = x + nx
            _y = y + ny
            if self.in_bounds(_x, _y):
                yield _x, _y

    def remove(self, x, y):
        group, _ = self.group_and_liberties(x, y)
        for i in group:
            self.set(*i, 0)

    def group_and_liberties(self, xx, yy):
        color = self.get(xx, yy)
        group = set()
        liberties = set()
        stack = [(xx, yy)]
        while stack:
            x, y = stack.pop()
            if (x, y) in group:
                continue
            group.add((x, y))
            for _x, _y in self.neighbors(x, y):
                field = self.get(_x, _y)
                if field == 0:
                    liberties.add((_x, _y))
                elif field == color:
                    stack.append((_x, _y))

        return group, liberties

    def snapshot(self):
        return tuple(tuple(row) for row in self.grid)

    def copy(self):
        new_board = Board(self.size)
        new_board.grid = [row.copy() for row in self.grid]
        return new_board
