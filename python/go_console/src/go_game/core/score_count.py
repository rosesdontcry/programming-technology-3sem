def empty_region(board, xx, yy):
    region = set()
    borders = set()
    stack = [(xx, yy)]
    while stack:
        x, y = stack.pop()
        if (x, y) in region:
            continue
        region.add((x, y))
        for _x, _y in board.neighbors(x, y):
            cell = board.get(_x, _y)
            if cell == 0:
                stack.append((_x, _y))
            else:
                borders.add(cell)
    return region, borders


def territory_score(board, captured, komi, dead):
    b = board.copy()
    prisoners = {1: captured[1], -1: captured[-1]}

    for x, y in dead:
        cell = b.get(x, y)
        if cell != 0:
            prisoners[-cell] += 1
            b.set(x, y, 0)

    score = {1: prisoners[1], -1: prisoners[-1] + komi}

    seen = set()
    for y in range(b.size):
        for x in range(b.size):
            if b.get(x, y) == 0 and (x, y) not in seen:
                region, borders = empty_region(b, x, y)
                seen |= region
                if len(borders) == 1:
                    score[borders.pop()] += len(region)
    return score
