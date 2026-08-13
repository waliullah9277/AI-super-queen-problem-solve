# N-Superqueens (Amazon) Solver using Constraint Satisfaction Problem (CSP) & Backtracking

An efficient Python implementation to solve the **N-Superqueens (Amazon) Problem** using a recursive **Backtracking Algorithm** under the **Constraint Satisfaction Problem (CSP)** framework.

---

## 📌 Project Overview

The **N-Superqueens Problem** (also known as the **Amazon Problem**) is an extended variant of the classic **N-Queens Problem**. 

In chess, a **Superqueen (Amazon)** possesses the combined movement capabilities of both a **Queen** and a **Knight**. The objective of this project is to place $N$ non-attacking Superqueens on an $N \times N$ chessboard such that no two pieces can attack each other.

### Movement & Attack Rules:
1. **Queen Movement:** Attacks along any row, column, or diagonal line.
2. **Knight Movement:** Attacks in an "L-shape" (2 squares horizontally/vertically and 1 square perpendicular).

---

## 🎯 Objectives

- Model the N-Superqueens problem under the **Constraint Satisfaction Problem (CSP)** framework.
- Implement explicit constraint checking for both **Queen** and **Knight** attack vectors.
- Apply **Backtracking with early pruning** to explore valid board configurations efficiently.
- Display all valid solutions in a structured $2 \times 2$ grid format for optimal output visualization.

---

## 🧠 CSP Formulation

The problem is structured as a formal CSP:

* **Variables ($V$):** Column indices on the chessboard:  
  $$V = \{Q_0, Q_1, Q_2, \dots, Q_{N-1}\}$$
* **Domains ($D$):** Possible row indices for placing a Superqueen:  
  $$D = \{0, 1, 2, \dots, N-1\} \quad \forall Q_j \in V$$
* **Constraints ($C$):** For any two Superqueens placed at $(r_1, c_1)$ and $(r_2, c_2)$:
  1. **Row Constraint:** $r_1 \neq r_2$
  2. **Diagonal Constraint:** $\vert{}r_1 - r_2\vert{} \neq \vert{}c_1 - c_2\vert{}$
  3. **Knight Move Constraint:** $(r_1 - r_2, c_1 - c_2) \notin \{(\pm 1, \pm 2), (\pm 2, \pm 1)\}$

---

## 📂 Project Structure

```text
├── problem1.py        # Core Python script containing the N-Superqueens Backtracking solver
├── OutputSS/          # Directory containing output screenshots for documentation
│   └── output1.png    # Terminal output screenshot
└── README.md          # Project documentation


### 💻 Algorithm & Logic Description

* **Board Representation:** An $N \times N$ matrix initialized with `0`s (empty cells). A placed Superqueen is marked as `1` (displayed as `'S'`).
* **Safety Function (`is_safe`):** Before placing a Superqueen at `(row, col)`, the solver checks:
  * Left side of the current row.
  * Upper-left and lower-left diagonals.
  * Leftward Knight jump offsets: `(-2, -1)`, `(-1, -2)`, `(1, -2)`, and `(2, -1)`.
* **Backtracking Engine (`solve_sq_util`):**
  * Placed column-by-column recursively.
  * If a dead-end is hit, the algorithm resets `board[row][col] = 0` (**backtracks**) and evaluates the next row option.
* **Grid Output Formatter (`print_2x2_grid`):** Collects solutions and prints them side-by-side in a compact $2 \times 2$ grid layout.

---

### 🚀 How to Run

#### Prerequisites
* **Python 3.x** installed on your system.

#### Execution Steps

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/waliullah9277/AI-Map-Coloring-Exam-Scheduling-CSP.git](https://github.com/waliullah9277/AI-Map-Coloring-Exam-Scheduling-CSP.git)
   cd AI-Map-Coloring-Exam-Scheduling-CSP

🛠 Tech Stack
Programming Language: Python 3

Algorithm Technique: Recursive Backtracking, Depth-First Search (DFS)

Domain: Artificial Intelligence / Constraint Satisfaction Problems (CSP)

👤 Author
Name: Waliullah (ID: 223015026)

Department: Department of Computer Science and Engineering (CSE)

Institution: Green University of Bangladesh (GUB)
