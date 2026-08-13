all_solutions = []

def store_board(board, N):
    # Board state clone kore list-e rakhche
    solution = []
    for i in range(N):
        row_str = " ".join("S" if board[i][j] else "." for j in range(N))
        solution.append(row_str)
    all_solutions.append(solution)

def print_2x2_grid(solutions, N):
    if len(solutions) < 4:
        print("Less than 4 solutions found.")
        return

    # First row: Solution 1 and Solution 2 side-by-side
    print("Solution 1" + " " * (2 * N + 3) + "Solution 2")
    print("-" * (2 * N) + " " * 5 + "-" * (2 * N))
    for r in range(N):
        print(f"{solutions[0][r]}     {solutions[1][r]}")
    
    print("\n" + "=" * (4 * N + 5) + "\n")

    # Second row: Solution 3 and Solution 4 side-by-side
    print("Solution 3" + " " * (2 * N + 3) + "Solution 4")
    print("-" * (2 * N) + " " * 5 + "-" * (2 * N))
    for r in range(N):
        print(f"{solutions[2][r]}     {solutions[3][r]}")
    
    print("\nSolutions above")


def is_safe(board, row, col, N):
    # Same row
    for i in range(col):
        if board[row][i]:
            return False

    # Upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j]:
            return False
        i -= 1
        j -= 1

    # Lower-left diagonal
    i, j = row + 1, col - 1
    while i < N and j >= 0:
        if board[i][j]:
            return False
        i += 1
        j -= 1

    # Knight moves
    if col - 2 >= 0:
        if row - 1 >= 0 and board[row - 1][col - 2]:
            return False
        if row + 1 < N and board[row + 1][col - 2]:
            return False

    if col - 1 >= 0:
        if row - 2 >= 0 and board[row - 2][col - 1]:
            return False
        if row + 2 < N and board[row + 2][col - 1]:
            return False

    return True


def solve_sq_util(board, col, N):
    if col >= N:
        store_board(board, N)
        return True

    res = False
    for row in range(N):
        if is_safe(board, row, col, N):
            board[row][col] = 1
            res = solve_sq_util(board, col + 1, N) or res
            board[row][col] = 0

    return res


def solve_superqueens(N):
    global all_solutions
    all_solutions = []
    board = [[0] * N for _ in range(N)]

    if not solve_sq_util(board, 0, N):
        print("No solution exists")
    else:
        print_2x2_grid(all_solutions, N)


# Example execution
solve_superqueens(10)