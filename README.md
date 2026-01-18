---

# 🎓 Seating Chart Generator (Python)

A lightweight Python utility for generating randomized classroom seating charts while respecting teacher defined placement constraints.

This library is intentionally simple, readable, and easy to adapt for small to medium sized classes where flexibility matters more than heavy optimization.

---

## ✨ Features

* Randomized seat assignment
* Support for custom placement rules per student
* Front, middle, and back row awareness
* ASCII table visualization of seating layouts
* Minimal dependencies (standard library only)

---

## 📦 Installation

No external dependencies required.

```bash
git clone https://github.com/yourname/seating-chart
cd seating-chart
```

Or copy the file directly into your project.

---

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

---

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

---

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

---

## ⚙️ How It Works

1. Constraint bound students are placed first using randomized trial selection.
2. Each student is assigned to a random open seat that satisfies their rule.
3. Remaining students are filled randomly.
4. If a constrained student cannot be placed after multiple attempts, generation fails safely.

This design favors clarity and flexibility over optimal packing or backtracking.

---

## 📐 Visualization Utility

```python
draw_row(row, padding=0)
```

Renders a row as a fixed width ASCII table, useful for console output or quick inspection.

---

## 🚧 Limitations

* Not optimized for large classrooms
* No guarantee of global optimality
* No conflict resolution between multiple constraints
* Randomized, so different runs may produce different layouts

These are intentional tradeoffs to keep the code understandable and modifiable.

---

## 🛠️ Extending

Common ideas:

* Add left/right position checks
* Add adjacency rules (no neighbors)
* Implement backtracking for hard constraints
* Export to CSV or PDF

---

## 📄 License

MIT License.
Use freely in classrooms, tools, and educational software.

---
