import random
# -854 77 752 -842 78 764


def initBoard(size):
    board = [[0 for i in range(size)] for j in range(size)]

    # Bomb placement
    for i in range(size * size // 7):
        rowIdx = random.randint(0, size - 1)
        colIdx = random.randint(0, size - 1)

        board[rowIdx][colIdx] = "B"

        setNum(board, rowIdx, colIdx)

    return board


def setNum(board, row, col):
    eightDir = [[row + 1, col],
                [row - 1, col],
                [row, col + 1],
                [row, col - 1],
                [row + 1, col + 1],
                [row - 1, col + 1],
                [row + 1, col - 1],
                [row - 1, col - 1]]

    for indexes in eightDir:

        if 0 <= indexes[0] < len(board) and 0 <= indexes[1] < len(board):

            if board[indexes[0]][indexes[1]] != "B":

                board[indexes[0]][indexes[1]] += 1