import os

from ui.colors import *


def def_symbol(cell):
    if cell == 1:
        return f'{BLACK}●{RESET}'
    if cell == -1:
        return f'{WHITE}●{RESET}'
    return '+'


def draw_board(board):
    os.system("cls")
    n = board.size
    w = len(str(n))
    gap = 5 if n <= 9 else 3
    step = gap + 3

    sep = ' ' + '———' * (gap - 2) + ' '
    pad = ' ' * (w + 1)

    print(pad + ''.join(f'{j + 1:<{step}}' for j in range(n)))
    for i in range(n):
        print(f'{n - i:>{w}} ' + sep.join(def_symbol(c) for c in board.grid[i]))
        if i != n - 1:
            print(pad + ('│' + ' ' * (step - 1)) * n)


def draw_input_row(who):
    return input(f'\n Ходит {def_symbol(who)} ( x y | pass | quit):').strip().lower()
