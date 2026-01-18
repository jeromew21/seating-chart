import random


class Position:
    def __init__(self, row, col, count):
        self.row = row
        self.col = col
        self.count = count

    def __str__(self):
        return f"{self.row}, {self.col}, count={self.count}"

    def IsFront(self):
        return self.row <= 2

    def IsMiddle(self):
        return self.row > 1 and self.row < self.count - 2

    def IsBack(self):
        return self.row >= self.count - 2


def place_with_backtracking(result, positions, items, constraints, idx=0):
    if idx == len(items):
        return True

    student = items[idx]
    valid_positions = [
        p
        for row in positions
        for p in row
        if result[p.row][p.col] is None and constraints[student](p)
    ]
    random.shuffle(valid_positions)

    for p in valid_positions:
        result[p.row][p.col] = student
        if place_with_backtracking(result, positions, items, constraints, idx + 1):
            return True
        result[p.row][p.col] = None

    return False


def order_by_difficulty(items, positions, constraints):
    scored = []
    for s in items:
        count = sum(constraints[s](p) for row in positions for p in row)
        scored.append((count, s))
    scored.sort(key=lambda x: x[0])
    return [s for _, s in scored]


def generate(students_original, constraints, rows, seed=0):
    random.seed(seed)

    def random_open_position(result, positions):
        open_positions = []
        for row, row_list in enumerate(positions):
            for col, position in enumerate(row_list):
                if result[row][col] is None:
                    open_positions.append(position)
        return random.choice(open_positions)

    result = [[None for i in range(k)] for k in rows]
    positions = [
        [Position(row, col, len(row_list)) for col, _ in enumerate(row_list)]
        for row, row_list in enumerate(result)
    ]

    constrained = order_by_difficulty(constraints.keys(), positions, constraints)
    if not place_with_backtracking(result, positions, constrained, constraints):
        print("Failed to place constrained students.")
        return None

    for s in students_original:
        if s in constraints.keys():
            continue
        position = random_open_position(result, positions)
        result[position.row][position.col] = s
    return result


def draw_row(row_names_or_none, width=10, padding=0):
    print(" " * ((width + 1) * padding), end="")
    for i in range(len(row_names_or_none)):
        print(f"+{'-' * width}", end="")
    print("+")

    print(" " * ((width + 1) * padding), end="")
    for i, name in enumerate(row_names_or_none):
        if name is None:
            pad = width
            name = ""
        else:
            pad = width - len(name)
        left_pad = int(pad / 2)
        print("|", end="")
        print(f"{' ' * left_pad}{name}{' ' * (pad - left_pad)}", end="")
    print("|")

    print(" " * ((width + 1) * padding), end="")
    for i in range(len(row_names_or_none)):
        print(f"+{'-' * width}", end="")
    print("+")
