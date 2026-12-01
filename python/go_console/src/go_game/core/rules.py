from core.exceptions import IllegalMove


def move(board, x, y, color, banned):
    # в границах доски
    if not board.in_bounds(x, y):
        raise IllegalMove("vne granic")

    # свободное пересечение
    if board.get(x, y) != 0:
        raise IllegalMove("zanyato")

    _board = board.copy()
    _board.set(x, y, color)

    # захват
    captured = 0
    for _x, _y in board.neighbors(x, y):
        if _board.get(_x, _y) == -color:
            group, liberties = _board.group_and_liberties(_x, _y)
            if not liberties:
                _board.remove(_x, _y)
                captured += len(group)

    # суицид
    _, liberties = _board.group_and_liberties(x, y)
    if not liberties:
        raise IllegalMove("suicide")

    # ko (супер ко)
    if _board.snapshot in history:
        raise IllegalMove("ko")

    return _board, captured
