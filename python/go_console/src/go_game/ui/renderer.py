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
    size = board.size
    c_n = len(str(size))
    m_d = 3
    step = m_d + 3

    dash = ' ' + '—' * m_d + ' '
    space = ' ' * m_d

    print(space + ''.join(f'{j + 1:<{step}}' for j in range(size)))
    for i in range(size):
        print(f'{size - i:>{c_n}} ' + dash.join(def_symbol(c) for c in board.grid[i]))
        if i != size - 1:
            print(space + ('│' + ' ' * (step - 1)) * size)


def draw_input_row(who):
    return input(f'\n Ходит {def_symbol(who)} ( x y | pass | quit):').strip().lower()
