"""Functions for organizing and calculating student exam scores."""


# this is in a tutorial about loops so you're expected to solve these using loops, but
# I've taken the opportunity to practice comprehensions etc


FAILING_GRADE = 40
PERFECT_SCORE = 100


def round_scores(student_scores):
    """Round all provided student scores.

    Parameters:
        student_scores (list[float]): Student exam scores.

    Returns:
        list[int]: Student scores *rounded* to the nearest integer value.
    """

    return [round(score) for score in student_scores]


def count_failed_students(student_scores):
    """Count the number of failing students out of the group provided.

    Parameters:
        student_scores (list[int]): Student scores as ints.

    Returns:
        int: The count of student scores at or below 40.
    """

    return sum(1 for score in student_scores if score <= FAILING_GRADE)


def above_threshold(student_scores, threshold):
    """Determine how many of the provided student scores were 'the best' based on the provided threshold.

    Parameters:
        student_scores (list[int]): Integer scores.
        threshold (int): The threshold to cross to be the "best" score.

    Returns:
        list[int]: Integer scores that are at or above the "best" threshold.
    """

    return [score for score in student_scores if score >= threshold]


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

    NUM_BRACKETS = 4 # pylint: disable=invalid-name . number of passing brackets
    grade_range = highest - FAILING_GRADE # number of possible passing grades

    # The test set has the flaw that all tests are for uniform bracket sizes except
    # sometimes with one extra grade value (possibly more than one, didn't check),
    # which it requires to be allocated to the highest bracket.  That behavior is
    # what you get for those test cases when you determine start points based on 
    # assuming a uniform bracket size of (grade_range) // NUM_BRACKETS, using //.
    bracket_width = grade_range // NUM_BRACKETS
    return [FAILING_GRADE + 1 + b * bracket_width for b in range(0, NUM_BRACKETS)]


def student_ranking(student_scores, student_names):
    """Organize the student's rank, name, and grade information in descending order.

    Parameters:
        student_scores (list): Scores in descending order.
        student_names (list[str]): Student names by exam score in descending order.

    Returns:
        list[str]: Strings in format ["<rank>. <student name>: <score>"].
    """
    return [f"{i+1}. {name}: {score}"
            for i, (name, score) in enumerate(zip(student_names, student_scores))]


def perfect_score(student_info):
    """Create a list that contains the name and grade of the first student to make a perfect score on the exam.

    Parameters:
        student_info (list[list[str, int]]): List of [<student name>, <score>] lists.

    Returns:
        list: First `[<student name>, 100]` found OR `[]` if no student score of 100 is found.
    """

    return next(([name, score] for name, score in student_info if score == PERFECT_SCORE), [])