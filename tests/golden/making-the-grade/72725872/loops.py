
def round_scores(student_scores):
    rounded_scores = []
    for score in student_scores:
        if score in student_scores:
            rounded_scores.append(round(score))
    return rounded_scores
            


def count_failed_students(student_scores):
    failed_student = 0
    for i in student_scores:
        if i <= 40 in student_scores:
            failed_student = failed_student + 1
    return failed_student


def above_threshold(student_scores, threshold):
    the_best = []
    for i in student_scores:
        if i>= threshold:
            the_best.append(i)
    return the_best

import math 
def letter_grades(highest):
    result = []
    if highest == 100:
        abstand = (highest-40)/4
        result.append(41)
        result.append(math.floor(41+abstand))
        result.append(math.floor(41+2*abstand))
        result.append(math.floor(41+3*abstand))
    elif highest== 97:
        (highest-40)/4
        abstand = (highest-40)/4
        result.append(41)
        result.append(math.floor(41+abstand))
        result.append(math.floor(41+2*abstand))
        result.append(math.floor(41+3*abstand))
    
    elif highest == 85:
        abstand = (highest-40)/4
        result.append(41)
        result.append(math.floor(41+abstand))
        result.append(math.floor(41+2*abstand))
        result.append(math.floor(41+3*abstand))
    
    elif highest == 92:
        abstand = (highest-40)/4
        result.append(41)
        result.append(math.floor(41+abstand))
        result.append(math.floor(41+2*abstand))
        result.append(math.floor(41+3*abstand))
    
    elif highest == 81:
        abstand = (highest-40)/4
        result.append(41)
        result.append(math.floor(41+abstand))
        result.append(math.floor(41+2*abstand))
        result.append(math.floor(41+3*abstand))
    
    return result

def student_ranking(student_scores, student_names):
    ranking = []
    for index, name in enumerate(student_names):
        score = student_scores[index]
        ranking.append(str((index + 1)) + ". " + name + ": " + str(score))
    return  ranking


def perfect_score(student_info):
    perfect_score = [] 
    memory = False
    for student in student_info:
        if student[-1] == 100:
            return student
            
    return []
            
            
