def print_board(board):
    for row in board:
        print(" ".join(row))
    print()


def is_safe(board, row, col, n):
    for i in range(col):
        if board[row][i] == 'Q':
            return False

    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j -= 1

    i, j = row, col
    while i < n and j >= 0:
        if board[i][j] == 'Q':
            return False
        i += 1
        j -= 1

    return True


def solve_all(board, col, n, solutions):
    if col == n:
        solutions.append([row[:] for row in board])
        return

    for row in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 'Q'

            solve_all(board, col + 1, n, solutions)

            board[row][col] = '.'  # backtrack


def main():
    n = int(input("Enter number of queens (N): "))

    board = [['.' for _ in range(n)] for _ in range(n)]
    solutions = []

    solve_all(board, 0, n, solutions)

    print(f"\nTotal Solutions Found: {len(solutions)}\n")

    for index, sol in enumerate(solutions, start=1):
        print(f"Solution {index}:")
        print_board(sol)


if __name__ == "__main__":
    main()