# 🎓 Seating Chart Generator

A lightweight Python utility for generating randomized classroom seating charts while respecting teacher defined placement constraints.

This library is intentionally simple, readable, and easy to adapt for small to medium sized classes where flexibility matters more than heavy optimization.

## ✨ Features

* Randomized seat assignment
* Support for custom placement rules per student
* Front, middle, and back row awareness
* ASCII table visualization of seating layouts
* Minimal dependencies (standard library only)

## 📦 Installation

No external dependencies required.

```bash
git clone https://github.com/jeromew21/seating-chart
cd seating-chart
```

Or copy the file directly into your project.

## 🧠 Core Concepts

### `Position`

Represents a seat in the classroom.

```python
Position(row, col, count)
```

| Attribute | Description                   |
| --------- | ----------------------------- |
| `row`     | Row index (0 = front)         |
| `col`     | Column index                  |
| `count`   | Number of columns in this row |

Helper methods:

* `IsFront()`  → rows 0 to 2
* `IsMiddle()` → interior rows
* `IsBack()`   → last two rows

These allow you to express rules like:

```python
lambda pos: pos.IsFront()
```

## 🪑 Generating a Seating Chart

```python
chart = generate(students, constraints, rows)
```

| Parameter     | Description                                  |
| ------------- | -------------------------------------------- |
| `students`    | List of student names                        |
| `constraints` | Dict mapping student → predicate(Position)   |
| `rows`        | List describing row widths (ex: `[5, 5, 4]`) |

Returns a 2D list of names (or `None` if placement failed).

## 📝 Example

```python
students = [
    "Alice", "Bob", "Chris", "Diana",
    "Evan", "Fiona", "George", "Hannah"
]

rows = [4, 4]

constraints = {
    "Alice": lambda p: p.IsFront(),
    "George": lambda p: p.IsBack()
}

chart = generate(students, constraints, rows)

for row in chart:
    draw_row(row)
```

Example output:

```
+----------+----------+----------+----------+
|  Alice   |   Bob    |  Fiona   |  Chris   |
+----------+----------+----------+----------+
+----------+----------+----------+----------+
|  Diana   |  Hannah  |  George  |   Evan   |
+----------+----------+----------+----------+
```

## 🚧 Limitations

* Not optimized for large classrooms
* No guarantee of global optimality
* No conflict resolution between multiple constraints

## 🛠️ Extending

Ideas:

* Add left/right position checks
* Add adjacency rules (no neighbors, or distance constraints)
* Implement backtracking
* Export to CSV or PDF
* Support arbitrary layouts (e.g., desk groups)

## 📄 License

MIT License.
Use freely in classrooms, tools, and educational software.
