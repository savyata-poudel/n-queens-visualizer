import tkinter as tk
import time
import threading

CELL_SIZE = 60
DELAY = 0.4


class NQueensAnimated:
    def __init__(self, root, n):
        self.root = root
        self.n = n
        self.board = [['.' for _ in range(n)] for _ in range(n)]

        self.canvas = tk.Canvas(root, width=n * CELL_SIZE, height=n * CELL_SIZE)
        self.canvas.pack()

        self.status = tk.Label(root, text="Solving...", font=("Arial", 14))
        self.status.pack()

        threading.Thread(target=self.solve, args=(0,), daemon=True).start()

    # ---------------- DRAW BOARD ----------------
    def draw_board(self, current_row=-1, current_col=-1):
        self.canvas.delete("all")

        for r in range(self.n):
            for c in range(self.n):

                color = "white" if (r + c) % 2 == 0 else "light gray"

                x1 = c * CELL_SIZE
                y1 = r * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color)

                # Highlight current cell
                if r == current_row and c == current_col:
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2,
                        outline="red", width=3
                    )

                if self.board[r][c] == 'Q':
                    self.draw_queen(r, c)

        self.root.update()

    def draw_queen(self, r, c):
        x = c * CELL_SIZE + CELL_SIZE // 2
        y = r * CELL_SIZE + CELL_SIZE // 2
        self.canvas.create_text(x, y, text="♛", font=("Arial", 30), fill="red")

    # ---------------- SAFETY CHECK ----------------
    def is_safe(self, row, col):

        for i in range(col):
            if self.board[row][i] == 'Q':
                return False

        i, j = row, col
        while i >= 0 and j >= 0:
            if self.board[i][j] == 'Q':
                return False
            i -= 1
            j -= 1

        i, j = row, col
        while i < self.n and j >= 0:
            if self.board[i][j] == 'Q':
                return False
            i += 1
            j -= 1

        return True

    # ---------------- BACKTRACKING SOLVER ----------------
    def solve(self, col):

        if col == self.n:
            self.status.config(text="Solution Found!")
            return True

        for row in range(self.n):

            self.status.config(text=f"Trying Row {row}, Col {col}")

            self.draw_board(row, col)
            time.sleep(DELAY)

            if self.is_safe(row, col):

                self.board[row][col] = 'Q'
                self.draw_board(row, col)
                time.sleep(DELAY)

                if self.solve(col + 1):
                    return True

                # BACKTRACK STEP
                self.status.config(text=f"Backtracking from ({row}, {col})")
                self.board[row][col] = '.'

                self.draw_board(row, col)
                time.sleep(DELAY)

        return False


# ---------------- RUN APP ----------------
def start():
    n = int(input("Enter N for Queens: "))

    root = tk.Tk()
    root.title("N-Queens Animated Backtracking Visualizer")

    NQueensAnimated(root, n)

    root.mainloop()


if __name__ == "__main__":
    start()