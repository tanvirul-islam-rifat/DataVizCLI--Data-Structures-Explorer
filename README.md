# DataViz CLI — Data Structures Explorer

An interactive command-line application to explore, operate on, and visualize four fundamental data structures — **Linked List**, **Stack**, **Queue**, and **Binary Search Tree (BST)** — directly in the terminal.

Every operation is followed by a live ASCII visualization of the structure so you can watch it change in real time.

Built as a course project for **CSE220 – Data Structures** at BRAC University.

---

## Features

### Linked List
- Insert at Head, Tail, or any Position
- Delete by value
- Search by value (returns index)
- Reverse the entire list
- Live visualization after every operation

```
HEAD ──> [ 10 ] ──> [ 20 ] ──> [ 30 ] ──> NULL
(Linked List | size: 3)
```

### Stack (LIFO)
- Push and Pop
- Peek at top element
- Overflow / underflow detection
- Box-drawing ASCII visualization with TOP marker

```
┌───────────┐
│    30     │  ← TOP
├───────────┤
│    20     │
├───────────┤
│    10     │
└───────────┘
(Stack | LIFO | size: 3)
```

### Queue (FIFO)
- Enqueue at REAR, Dequeue from FRONT
- Peek at front element
- FRONT / REAR pointer labels shown in visualization

```
[ 100 ] ──> [ 200 ] ──> [ 300 ]
   ↑                       ↑
 FRONT                    REAR
← dequeue                       enqueue →
```

### Binary Search Tree (BST)
- Insert, Search, Delete
- All three traversals: Inorder, Preorder, Postorder
- Tree height calculation
- Search path displayed step by step
- Full tree structure rendered with branch connectors

```
[ 50 ]  ← root
├── [ 30 ]  (L)
│   ├── [ 20 ]  (L)
│   └── [ 40 ]  (R)
└── [ 70 ]  (R)
    ├── [ 60 ]  (L)
    └── [ 80 ]  (R)

Height   : 3
Inorder  : [20, 30, 40, 50, 60, 70, 80]  ← always sorted for a valid BST
```

---

## How to Run

```bash
# Clone the repository
git clone https://github.com/YourGitHubUsername/data-structures-explorer.git
cd data-structures-explorer

# Run the application (Python 3 required, no external libraries needed)
python3 dataviz.py
```

---

## Project Structure

```
data-structures-explorer/
├── dataviz.py    # All data structure classes + CLI menus
└── README.md
```

All four data structures are implemented from scratch using `Node` objects and pointer manipulation — no Python `list`, `deque`, or built-in tree structures are used internally.

---

## Technical Architecture

- **Language:** Python 3.x
- **Paradigm:** Object-Oriented Programming (OOP)
- **Data Storage:** In-memory only — no file persistence (structures reset each session by design)
- **Interface:** Command Line Interface (CLI) with nested menus per structure

## Core Engineering Practices Demonstrated

- **Pointer-based Implementation:** All structures built from scratch using `Node` objects with `next`, `left`, and `right` pointer fields — no Python built-in containers used internally
- **Recursive Algorithms:** BST insert, search, delete, traversals, and height calculation all implemented recursively with clean base cases
- **LIFO vs FIFO Semantics:** Stack and Queue share the same underlying `Node` class but enforce opposite access patterns — demonstrating how data structure *interface* defines behavior, not implementation
- **BST Delete (3 Cases):** Full implementation covering leaf deletion, single-child replacement, and two-child replacement via inorder successor — the most complex standard BST operation
- **Live ASCII Visualization:** Each class implements a `visualize()` method that renders its current state using Unicode box-drawing characters and pointer labels after every operation
- **Inorder Invariant:** The BST visualization prints the inorder traversal after every change, demonstrating that it always produces a sorted sequence — a core property of BSTs

## Author

**Md. Tanvirul Islam Rifat**

- **GitHub:** [@YourGitHubUsername](https://github.com/YourGitHubUsername)
- **LinkedIn:** [Your LinkedIn Profile](https://linkedin.com/in/YourLinkedInProfile)
