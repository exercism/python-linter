def color_code(color):
    color_value={'black': 0,'brown': 1,
                 'red': 2,
                 'orange': 3,
                 'yellow': 4,
                 'green': 5,
                 'blue': 6,
                 'violet': 7,
                 'grey': 8,
                 'white': 9}
    if color in color_value:
        return color_value[color]
    pass


def colors():
    expected = [
            "black",
            "brown",
            "red",
            "orange",
            "yellow",
            "green",
            "blue",
            "violet",
            "grey",
            "white",
        ]
    return expected
    pass
