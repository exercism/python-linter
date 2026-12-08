"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores):
    """Round all provided student scores.

    Parameters:
        student_scores (list[float]): Student exam scores.

    Returns:
        list[int]: Student scores *rounded* to the nearest integer value.
    """
    i = 0
    while True:
        if i >= len(student_scores):
            break
        student_scores[i] = int(round(student_scores[i]))
        i += 1
    
    return student_scores


def count_failed_students(student_scores):
    """Count the number of failing students out of the group provided.

    Parameters:
        student_scores (list[int]): Student scores as ints.

    Returns:
        int: The count of student scores at or below 40.
    """
    failed_students = 0
    for score in student_scores:
        if score <= 40:
            failed_students += 1
    return failed_students


def above_threshold(student_scores, threshold):
    """Determine how many of the provided student scores were 'the best' based on the provided threshold.

    Parameters:
        student_scores (list[int]): Integer scores.
        threshold (int): The threshold to cross to be the "best" score.

    Returns:
        list[int]: Integer scores that are at or above the "best" threshold.
    """
    good_scores = []
    for score in student_scores:
        if score >= threshold:
            good_scores.append(score)
    return good_scores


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

    
    # Calculate the even step increment between 40 and the highest score across 4 grade intervals
    import math
    step = (highest - 41) / 4    
    thresholds = [41]
    # Use range to generate the multiplier for each step (1 for D, 2 for C, 3 for B, 4 for A)
    for i in range(1, 4):
        score = 41 + (i * step)
        thresholds.append(math.ceil(score))
        
    return thresholds


def student_ranking(student_scores, student_names):
    """Organize the student's rank, name, and grade information in descending order.

    Parameters:
        student_scores (list): Scores in descending order.
        student_names (list[str]): Student names by exam score in descending order.

    Returns:
        list[str]: Strings in format ["<rank>. <student name>: <score>"].
    """

    rank_list = []
    for index, score in enumerate(student_scores):
        rank_list.append(f"{index + 1}. {student_names[index]}: {score}")
    return rank_list


def perfect_score(student_info):
    """Create a list that contains the name and grade of the first student to make a perfect score on the exam.

    Parameters:
        student_info (list[list[str, int]]): List of [<student name>, <score>] lists.

    Returns:
        list: First `[<student name>, 100]` found OR `[]` if no student score of 100 is found.
    """
    # Initialize the result as an empty list in case no 100 is found
    result = []
    
    for student in student_info:
        # student[1] is the score. If it's not 100, skip to the next student.
        if student[1] != 100:
            continue
            
        # If we reach this point, it means a perfect score of 100 was found
        result = student
        break  # Exit the loop immediately since we only need the first one
        
    return result

    
    
