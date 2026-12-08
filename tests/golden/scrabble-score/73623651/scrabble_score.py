
def score(word):
    points = {
        1: "AEIOULNRST",
        2: "DG",
        3: "BCMP",
        4: "FHVWY",
        5: "K",
        8: "JX",
        10: "QZ"
    }

    total = 0

    word = word.upper()

    for char in word:
        for value in points:
            if char in points[value]:
                total = total + value
                break

    return total

