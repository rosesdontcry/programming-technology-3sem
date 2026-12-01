from core.game import Game
from ui.renderer import draw_board, draw_input_row
from core.exceptions import IllegalMove
from core.score_count import *

def mark_dead(board, size):
    view = board.copy()
    dead = set()
    while True:
        draw_board(view)
        cmd = input("\nМёртвая группа (x y, пустая строка - закончить): ").strip()
        if not cmd:
            return dead
        try:
            col, row = map(int, cmd.split())
            x, y = col - 1, size - row
            if view.in_bounds(x, y) and view.get(x, y) != 0:
                group, _ = view.group_and_liberties(x, y)
                dead |= group
                view.remove(x, y)           # убираем группу с экрана
        except ValueError:
            pass

def start_game(size):
    game = Game(size)
    while not game.is_over:
        draw_board(game.board)
        cmd = draw_input_row(game.current_player)
        if cmd == "quit":
            return
        if cmd == "pass":
            game.pass_turn()
            continue
        try:
            col, row = map(int, cmd.split())
            game.play(col - 1, size - row)
        except (ValueError, IllegalMove):
            pass

    dead = mark_dead(game.board, size)
    draw_board(game.board)
    score = territory_score(game.board, game.captured, game.komi, dead)
    print(f"чёрные: {score[1]}  белые: {score[-1]}")
    print("победили чёрные" if score[1] > score[-1] else "победили белые")


if __name__ == "__main__":
    start_game(size=19)
