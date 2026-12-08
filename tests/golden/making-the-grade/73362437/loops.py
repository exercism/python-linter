"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores):
    """Round all provided student scores.

    Parameters:
        student_scores (list[float]): Student exam scores.

    Returns:
        list[int]: Student scores *rounded* to the nearest integer value.
    """

    for idx, score in enumerate(student_scores):
        student_scores[idx] = round(score)
    return student_scores


def count_failed_students(student_scores):
    """Count the number of failing students out of the group provided.

    Parameters:
        student_scores (list[int]): Student scores as ints.

    Returns:
        int: The count of student scores at or below 40.
    """
    
    passing_score = 40
    count_lower_passing_score = 0
    for score in student_scores:
        if score <= passing_score:
            count_lower_passing_score += 1
    return count_lower_passing_score


def above_threshold(student_scores, threshold):
    """Determine how many of the provided student scores were 'the best' based on the provided threshold.

    Parameters:
        student_scores (list[int]): Integer scores.
        threshold (int): The threshold to cross to be the "best" score.

    Returns:
        list[int]: Integer scores that are at or above the "best" threshold.
    """

    passing_threshold_scores = []
    for score in student_scores:
        if score >= threshold:
            passing_threshold_scores.append(score)
    return passing_threshold_scores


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

    GRADE_THRESHOLD_COUNT = 4
    passing_score = 40

    grade_thresholds = [passing_score + 1]
    increment = (highest - passing_score) / GRADE_THRESHOLD_COUNT
    
    for _ in range(GRADE_THRESHOLD_COUNT - 1):
        grade_thresholds.append(int(grade_thresholds[-1] + increment))
    return grade_thresholds


def student_ranking(student_scores, student_names):
    """Organize the student's rank, name, and grade information in descending order.

    Parameters:
        student_scores (list): Scores in descending order.
        student_names (list[str]): Student names by exam score in descending order.

    Returns:
        list[str]: Strings in format ["<rank>. <student name>: <score>"].
    """

    student_ranks = []
    for idx, score in enumerate(student_scores):
        student_ranks.append('{0}. {1}: {2}'.format(idx + 1, student_names[idx], score))
    return student_ranks


def perfect_score(student_info):
    """Create a list that contains the name and grade of the first student to make a perfect score on the exam.

    Parameters:
        student_info (list[list[str, int]]): List of [<student name>, <score>] lists.

    Returns:
        list: First `[<student name>, 100]` found OR `[]` if no student score of 100 is found.
    """
    FULL_SCORE = 100
    full_scores = []
    for score_pair in student_info:
        student_score = score_pair[1]
        if (student_score == FULL_SCORE):
            full_scores = score_pair
            break
    return full_scores
