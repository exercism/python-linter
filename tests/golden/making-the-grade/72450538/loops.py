"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores):
   yeni_liste = []
    
   for puan in student_scores:
       yeni_puan = round(puan)
       yeni_liste.append(yeni_puan)
   return yeni_liste
print(round_scores([90.33,20.14]))

       

def count_failed_students(student_scores):
    sayac = 0
    for puan in student_scores:
        if puan <= 40:
            sayac += 1
    return sayac
print(count_failed_students([90,10,15,25,60,70]))

def above_threshold(student_scores, threshold):
    yeni_liste = []
    for puan in student_scores:
        if puan >= threshold:
           yeni_liste.append(puan)
    return yeni_liste
print(above_threshold([90,30,75,60,80],75))



def letter_grades(highest):
     not_farkı = highest - 40
     harf_notu_aralığı = not_farkı // 4
     liste = []
     for i in range(4):
         alt_sınır = 41 + (i * harf_notu_aralığı)
         liste.append(alt_sınır)
     return liste
print(letter_grades(60))


def student_ranking(student_scores, student_names):
    yeni_liste = []
    for i, name in enumerate(student_names):
        yeni_liste.append(f"{i+1}. {name}: {student_scores[i]}")
    return yeni_liste
print(student_ranking([100,90,80,70],["Yasin","Yaren","Ali","Deniz"]))

        

def perfect_score(student_info):
    for öğrenci in student_info:
        if öğrenci[1] == 100:
            return öğrenci
    return [] 
print(perfect_score([["Yasin",90],["Yaren",100]]))