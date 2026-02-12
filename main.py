#!/usr/bin/env python3
from checkmate import checkmate

def main():
    #====Board for staff testing====
    validBoard = """\
    R...
    .K..
    ..P.
    ....\
    """

    #====Board for test case====
    
    notSquareBoard = """\
    .R..
    ..K.
    ...P
    ...\
    """

    boardNoking = """\
    .R..
    ....
    ....
    ....\
    """

    boardkingkern1 = """\
    .R..
    ..K.
    .K..
    ....\
    """

    boardOnlyking = """\
    ....
    ....
    .K..
    ....\
    """

    notstrboard = [".K", ".P"]

    emptyBoard=""

    bigBoard = """\
    R.........
    ..........
    ..K.......
    ..........
    .....P....
    ..........
    ........X.
    ..........
    ..@.......
    ..........\
    """

    maiDoncheck = """\
    B...
    .P..
    ..K.
    ....\
    """

    #====Board for testing====
    # checkmate(validBoard)

    # ====Board for test case====
    checkmate(notSquareBoard)
    checkmate(boardNoking)
    checkmate(boardkingkern1)
    checkmate(boardOnlyking)
    checkmate(notstrboard)
    checkmate(emptyBoard)
    checkmate(bigBoard)
    checkmate(maiDoncheck)
if __name__ == "__main__":
    main()