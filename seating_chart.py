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


def generate(students_original, constraints, rows):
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
    student_count = len(students_original)
    students_clone = [i for i in students_original]
    for student in constraints:
        students_clone.remove(student)
        if student in constraints.keys():
            tries = 0
            while True:
                position = random_open_position(result, positions)
                if constraints[student](position):
                    result[position.row][position.col] = student
                    break
                tries += 1
                if tries > student_count:
                    print(f"Failed to satisfy for {student}")
                    return None

    for _ in range(len(students_clone)):
        index = random.randint(0, len(students_clone) - 1)
        student = students_clone.pop(index)
        position = random_open_position(result, positions)
        result[position.row][position.col] = student
    return result


def draw_row(row_names_or_none, padding=0):
    width = 10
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
