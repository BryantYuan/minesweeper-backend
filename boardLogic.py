from revealBoard import reveal


def nextMove(realBoard, hiddenBoard, moveRow, moveCol):
    if hiddenBoard[moveRow][moveCol] == "B":
        return False

    elif hiddenBoard[moveRow][moveCol] >= 1 :
        realBoard[moveRow][moveCol] = hiddenBoard[moveRow][moveCol]

    else:

        reveal(realBoard, hiddenBoard, moveRow, moveCol)

    return realBoard