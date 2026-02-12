#!/usr/bin/env python3
from checkmate import checkmate

def main():
    #====Board for testing====
    validBoard = """\
    R...
    .K..
    ..P.
    ....\
    """

    notSquareBoard = """\
    .R..
    ..K.
    ...P
    ...\
    """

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
    #====Board for testing====
    checkmate(validBoard)

if __name__ == "__main__":
    main()
