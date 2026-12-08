"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores):
    new_student_scores = []
    for scores in student_scores:
        new_scores = round(scores)
        new_student_scores.append(new_scores)
    return new_student_scores


def count_failed_students(student_scores):
    i=0
    for scores in student_scores:
        int(scores)
        if scores <= 40:
            i +=1
    return i


def above_threshold(student_scores, threshold):
    new_list = []
    for scores in student_scores:
        if scores >= threshold:
            new_list.append(scores)
    return new_list
        


def letter_grades(highest):
    gap = (highest - 40) / 4
    D = 41
    C = int(D + 1 * gap)
    B = int(D + 2 * gap)
    A = int(D + 3 * gap)
    result = [D,C,B,A]
    return result
   


def student_ranking(student_scores, student_names):
    new_list = []
    for i,name in enumerate(student_names):
        items = f"{i + 1}. {name}: {student_scores[i]}"
        new_list.append(items)
    return new_list
        


def perfect_score(student_info):
    for item in student_info:
        if item[1] == 100:
            return item
    else:
        return[]
        