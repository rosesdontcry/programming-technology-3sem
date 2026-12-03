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


def area_score(board, komi, dead=()):
    b = board.copy()
    for x, y in dead:
        b.set(x, y, 0)                   # мёртвые камни просто исчезают

    score = {1: 0, -1: komi}
    seen = set()
    for y in range(b.size):
        for x in range(b.size):
            cell = b.get(x, y)
            if cell != 0:
                score[cell] += 1         # камень на доске = 1 очко
            elif (x, y) not in seen:
                region, borders = empty_region(b, x, y)
                seen = seen.union(region)
                if len(borders) == 1:    # область окружена одним цветом
                    score[borders.pop()] += len(region)
    return score
