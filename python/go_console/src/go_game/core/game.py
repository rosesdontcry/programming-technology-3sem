from core.board import Board
from core.rules import move


class Game:
    def __init__(self, size, komi=6.5):
        self.board = Board(size)
        self.current_player = 1
        self.captured = {1: 0, -1: 0}
        self.komi = komi
        self.passes = 0
        self.previous = self.board.copy()

    def play(self, x, y):
        new_board, captured = move(
            self.board, x, y, self.current_player, self.previous
        )
        self.previous = self.board
        self.board = new_board
        self.captured[self.current_player] += captured
        self.passes = 0
        self.current_player = -self.current_player

    def pass_turn(self):
        self.previous = self.board
        self.passes += 1
        self.current_player = -self.current_player

    def stones_left(self, player):
        start = (self.board.size ** 2 + 1) // 2 if player == 1 else self.board.size ** 2 // 2
        on_board = sum(row.count(player) for row in self.board.grid)
        return start - on_board - self.captured[-player]

    @property
    def is_over(self):
        return self.passes >= 2
