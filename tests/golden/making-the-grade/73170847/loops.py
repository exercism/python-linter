"""Functions for organizing and calculating student exam scores."""












def round_scores(student_scores):
    """Declares a new_list list outside of loop, defines a variable called rounded_score, appends our new_list with the rounded values of student_scores, returns new_list when done """
    new_list = []
    for score in (student_scores):
        rounded_score = round(score)
        new_list.append(rounded_score)
    return new_list
       
        
        
        
        
    
        
    
        
        

   
   
    
        
        
        
        



def count_failed_students(student_scores):
    """Defines failing as 0 outside of loop, adds +1 for each value in student_scores that is less than or equal to 40. Returns failing."""
    failing = 0 
    for scores in student_scores:
        if scores <= 40:
            failing +=1
    return failing

def above_threshold(student_scores, threshold):
    """Creates a list called best, iterates through each value in student scores, checks if it's above given threshold, adds to best if true and returns outside of loop."""
    best = []
    for scores in student_scores:
        if scores >= threshold:
            best.append(scores)
    return best


 

def letter_grades(highest):
    """Assigns grade_numeric list with a value of 41. Calculates the interval by subtracting the entered score by 40, then dividng it by 4. Defines the lower threshold to low_score. While grade_numeric list length is below 4, low_score gets the interval value added, and appended to our list. Returns the list when done. """
    grade_numeric = [41]
    interval = (highest - 40) // 4 
    low_score = 41
    while len(grade_numeric) < 4: 
        low_score += interval
        grade_numeric.append(low_score)
    return grade_numeric








   










def student_ranking(student_scores, student_names):
    """Creates a new list and a counter for our loop. while counter is below list length, rank. name: score ' are added to our list. returns list after i > len'"""
    new_list = []
    i = 0
    while i < len(student_scores):
        score = student_scores[i]
        name = student_names[i]
        rank = i + 1 
        new_list.append(f'{rank}. {name}: {score}')
        i += 1 
    return new_list
     
     
    
       
       
       

       

       
       
       










        

        

    


def perfect_score(student_info):
    """sorts through student_info, finds the first instance of 100 and returns that list. If 100 doesn't appear, returns an empty list."""
    for lists in student_info:
        if str(lists).__contains__("100"):
            return lists
    return []
    
        
    
        
    
    
        
    
        
        
    
        
    
    
   
  

