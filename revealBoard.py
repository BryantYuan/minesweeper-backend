def reveal(board, original, x, y):
    # Check bounds
    if x < 0 or y < 0 or x >= len(board) or y >= len(board[0]):
        return

    # Stop if already revealed
    if board[x][y] == "S":
        return



    # If this cell has a number > 0, stop expanding
    if original[x][y] != 0:
        board[x][y] = original[x][y]
        return

    board[x][y] = "S"

    # Check all 8 directions
    directions = [
        [1, 0], [-1, 0], [0, 1], [0, -1],
        [1, 1], [-1, 1], [1, -1], [-1, -1]
    ]

    for dx, dy in directions:
        reveal(board, original, x + dx, y + dy)