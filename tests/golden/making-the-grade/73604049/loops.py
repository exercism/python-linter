"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores):
    score=[]
    for i in range(len(student_scores)):
        score.append(int(round(student_scores[i])))
    return score
    """Round all provided student scores.

    Parameters:
        student_scores (list[float]): Student exam scores.

    Returns:
        list[int]: Student scores *rounded* to the nearest integer value.
    """

    pass


def count_failed_students(student_scores):
    sum=0
    for i in range(len(student_scores)):
        if student_scores[i]<=40:
            sum+=1
    return sum
    """Count the number of failing students out of the group provided.

    Parameters:
        student_scores (list[int]): Student scores as ints.

    Returns:
        int: The count of student scores at or below 40.
    """

    pass


def above_threshold(student_scores, threshold):
    student_scores=round_scores(student_scores)
    list=[]
    for i in range(len(student_scores)):
        if student_scores[i]>=threshold:
            list.append(student_scores[i])
    return list
    """Determine how many of the provided student scores were 'the best' based on the provided threshold.

    Parameters:
        student_scores (list[int]): Integer scores.
        threshold (int): The threshold to cross to be the "best" score.

    Returns:
        list[int]: Integer scores that are at or above the "best" threshold.
    """

    pass


def letter_grades(highest):
    level=round((highest-40)/4)
    D=41
    C=41+level
    B=41+level*2
    A=41+level*3

    return [D,C,B,A]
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

    pass


def student_ranking(student_scores, student_names):
    result = [] # 准备一个空列表装结果
    
    # len(student_scores) 是列表长度，range 帮你生成 0, 1, 2...
    for i in range(len(student_scores)):
        rank = i + 1             # 排名是从1开始的，所以要加1
        score = student_scores[i] # 拿出第 i 个分数
        name = student_names[i]   # 拿出第 i 个名字
        
        # 用 f-string 拼接成要求的样子
        text = f"{rank}. {name}: {score}"
        
        result.append(text) # 把拼好的字符串塞进结果列表
        
    return result
    """Organize the student's rank, name, and grade information in descending order.

    Parameters:
        student_scores (list): Scores in descending order.
        student_names (list[str]): Student names by exam score in descending order.

    Returns:
        list[str]: Strings in format ["<rank>. <student name>: <score>"].
    """

    pass


def perfect_score(student_info):
    for i in range(len(student_info)):
      while student_info[i][1]==100:
          return student_info[i]
          break
    return []
    """Create a list that contains the name and grade of the first student to make a perfect score on the exam.

    Parameters:
        student_info (list[list[str, int]]): List of [<student name>, <score>] lists.

    Returns:
        list: First `[<student name>, 100]` found OR `[]` if no student score of 100 is found.
    """

    pass
