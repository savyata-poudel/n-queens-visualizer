import tkinter as tk
import time
import threading

CELL_SIZE = 60


class NQueensGUI:
    def __init__(self, root, n):
        self.root = root
        self.n = n
        self.board = [['.' for _ in range(n)] for _ in range(n)]

        self.canvas = tk.Canvas(root, width=n * CELL_SIZE, height=n * CELL_SIZE)
        self.canvas.pack()

        self.draw_board()

        # Run solving in separate thread (so GUI doesn't freeze)
        threading.Thread(target=self.solve, args=(0,), daemon=True).start()

    def draw_board(self):
        self.canvas.delete("all")

        for row in range(self.n):
            for col in range(self.n):

                color = "white" if (row + col) % 2 == 0 else "gray"

                x1 = col * CELL_SIZE
                y1 = row * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color)

                if self.board[row][col] == 'Q':
                    self.draw_queen(row, col)

        self.root.update()

    def draw_queen(self, row, col):
        x = col * CELL_SIZE + CELL_SIZE // 2
        y = row * CELL_SIZE + CELL_SIZE // 2

        self.canvas.create_text(x, y, text="♛", font=("Arial", 32), fill="red")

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

    def solve(self, col):

        if col == self.n:
            return True

        for row in range(self.n):

            if self.is_safe(row, col):

                self.board[row][col] = 'Q'
                self.draw_board()
                time.sleep(0.5)  # 👈 animation speed

                if self.solve(col + 1):
                    return True

                # BACKTRACK
                self.board[row][col] = '.'
                self.draw_board()
                time.sleep(0.3)

        return False


def start():
    n = int(input("Enter N for Queens: "))

    root = tk.Tk()
    root.title("N-Queens Visualizer (Backtracking)")

    NQueensGUI(root, n)

    root.mainloop()


if __name__ == "__main__":
    start()