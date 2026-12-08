#!/usr/bin/python3
from collections.abc import Iterator


def lines(board: list[str]) -> Iterator[str]:
    for line in board + ["".join(col) for col in zip(*board)]:
        yield line
    yield board[0][0] + board[1][1] + board[2][2]
    yield board[2][0] + board[1][1] + board[0][2]


def gamestate(board: list[str]) -> str:
    symbols = dict.fromkeys("X O", 0)
    for row in board:
        for char in row:
            symbols[char] += 1
    winners: set[str] = set()
    for line in lines(board):
        if len(set(line)) == 1 and line[0] in {"X", "O"}:
            winners.add(line[0])
    if len(winners) == 2:
        raise ValueError(
            "Impossible board: game should have ended after the game was won")
    if len(winners) == 1:
        return "win"
    if symbols["O"] > symbols["X"]:
        raise ValueError("Wrong turn order: O started")
    if symbols["X"] - symbols["O"] >= 2:
        raise ValueError("Wrong turn order: X went twice")
    if symbols[" "] > 0:
        return "ongoing"
    return "draw"
