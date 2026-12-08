def round_scores(student_scores):
    gerundet = []
    for score in student_scores:
        gerundet.append(round(score))
    return gerundet


print(round_scores([90.33, 40.5, 55.44, 70.05,
      30.55, 25.45, 80.45, 95.3, 38.7, 40.3]))


def count_failed_students(student_scores):
    anzahl = 0
    for score in student_scores:
        if score <= 40:
            anzahl += 1
    return anzahl


print(count_failed_students([90, 40, 55, 70, 30, 25, 80, 95, 38, 40]))


def above_threshold(student_scores, threshold):
    beste = []
    for score in student_scores:
        if score >= threshold:
            beste.append(score)
    return beste


print(above_threshold([90, 40, 55, 70, 30, 68, 70, 75, 83, 96], 75))


def letter_grades(highest):
    stück = (highest - 40) // 4
    grenzen = []
    for i in range(4):
        grenzen.append(41 + i * stück)
    return grenzen


print(letter_grades(88))


def student_ranking(student_scores, student_names):
    rangliste = []
    for index, name in enumerate(student_names):
        rangliste.append(f"{index + 1}. {name}: {student_scores[index]}")
    return rangliste


print(student_ranking([100, 99, 90, 84, 66, 53, 47], ['Joci', 'Sara', 'Kora', 'Jan',
      'John', 'Bern', 'Fred']))


def perfect_score(student_info):
    for student in student_info:
        if student[1] == 100:
            return student
    return []


print(perfect_score([["Charles", 90], ["Tony", 80], ["Alex", 100]]))