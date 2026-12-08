"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores):
    """Round all provided student scores.

    Parameters:
        student_scores (list[float]): Student exam scores.

    Returns:
        list[int]: Student scores *rounded* to the nearest integer value.
    """
    result=[]
    for score in student_scores:
        score=round(score)
        result.append(score)
                    
    return(result)
        
        

    pass


def count_failed_students(student_scores):
    """Count the number of failing students out of the group provided.

    Parameters:
        student_scores (list[int]): Student scores as ints.

    Returns:
        int: The count of student scores at or below 40.
    """
    i=0
    student_scores = round_scores(student_scores)
    for score in student_scores:
        if score <= 40:
            i = i+1
    return i




def above_threshold(student_scores, threshold):
    """Determine how many of the provided student scores were 'the best' based on the provided threshold.

    Parameters:
        student_scores (list[int]): Integer scores.
        threshold (int): The threshold to cross to be the "best" score.

    Returns:
        list[int]: Integer scores that are at or above the "best" threshold.
    """
    student_scores = round_scores(student_scores)
    result = []
    for score in student_scores:
        if score >= threshold:
            result.append(score)
    return result
        
    
    

    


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
    
    data = (highest - 40) // 4
    result = []
    for i in range(0,4,1):
        j = 41 + data*i        
        result.append(j)
    return result



def student_ranking(student_scores, student_names):
    """Organize the student's rank, name, and grade information in descending order.

    Parameters:
        student_scores (list): Scores in descending order.
        student_names (list[str]): Student names by exam score in descending order.

    Returns:
        list[str]: Strings in format ["<rank>. <student name>: <score>"].
    """
    result = []
    for idx,name in enumerate(student_names,start=1):
        score = student_scores[idx - 1]
        line = f"{idx}. {name}: {score}"
        result.append(line)
    return result



def perfect_score(student_info):
    """Create a list that contains the name and grade of the first student to make a perfect score on the exam.

    Parameters:
        student_info (list[list[str, int]]): List of [<student name>, <score>] lists.

    Returns:
        list: First `[<student name>, 100]` found OR `[]` if no student score of 100 is found.
    """
    for inf in student_info:
        name = inf[0]
        score = inf[1]
        if score == 100:
            return inf
    else:
        return []
            
        
        
    

    pass
