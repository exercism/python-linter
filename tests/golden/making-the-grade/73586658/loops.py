"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores):
    rezultat=[]
    """Round all provided student scores.

    Parameters:
        student_scores (list[float]): Student exam scores.

    Returns:
        list[int]: Student scores *rounded* to the nearest integer value.
    """

    for nota in student_scores:
        rezultat.append(round(nota))
    return rezultat
    
         


def count_failed_students(student_scores):
    g=0
    """Count the number of failing students out of the group provided.

    Parameters:
        student_scores (list[int]): Student scores as ints.

    Returns:
        int: The count of student scores at or below 40.
    """

    for nota in student_scores:
        if nota <=40:
            g=g+1
    return g


def above_threshold(student_scores, threshold):
    best=[]
    """Determine how many of the provided student scores were 'the best' based on the provided threshold.

    Parameters:
        student_scores (list[int]): Integer scores.
        threshold (int): The threshold to cross to be the "best" score.

    Returns:
        list[int]: Integer scores that are at or above the "best" threshold.
    """

    for nota in student_scores:
        if nota >= threshold:
            best.append(nota)
    return best


def letter_grades(highest):
    """Create a list of grade thresholds based on the provided highest grade.

    Parameters:
        highest (int): The value of the highest exam score.

    Returns:
        list[int]: Lower threshold scores for each D-A letter grade interval.

        For example, where the highest score is 100, and failing is <= 40,
        The result would be [41, 56, 71, 86]:
            41 <= "D" <= 55
            56 <= "C" <= 70
            71 <= "B" <= 85
            86 <= "A" <= 100
    """
    praguri=[]
    pas=(highest-40)//4
    for i in range(4):
        praguri.append(40+i*pas+1)
    return praguri

    


def student_ranking(student_scores, student_names):
    """Organize the student's rank, name, and grade information in descending order.

    Parameters:
        student_scores (list): Scores in descending order.
        student_names (list[str]): Student names by exam score in descending order.

    Returns:
        list[str]: Strings in format ["<rank>. <student name>: <score>"].
    """

    
    rezultat = []
    for i in range(len(student_scores)):
        rezultat.append(f"{i + 1}. {student_names[i]}: {student_scores[i]}")
    return rezultat


def perfect_score(student_info):
    """Create a list that contains the name and grade of the first student to make a perfect score on the exam.

    Parameters:
        student_info (list[list[str, int]]): List of [<student name>, <score>] lists.

    Returns:
        list: First `[<student name>, 100]` found OR `[]` if no student score of 100 is found.
    """

    
    for elev in student_info:
        if elev[1] == 100:
            return elev
    return []
       
