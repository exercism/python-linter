"""
This exercise stub and the test suite contain several enumerated constants.

Enumerated constants can be done with a NAME assigned to an arbitrary,
but unique value. An integer is traditionally used because it’s memory
efficient.
It is a common practice to export both constants and functions that work with
those constants (ex. the constants in the os, subprocess and re modules).

You can learn more here: https://en.wikipedia.org/wiki/Enumerated_type
"""

# Possible sublist categories.
# Change the values as you see fit.
SUBLIST = 'sublist'
SUPERLIST = 'superlist'
EQUAL = 'equal'
UNEQUAL = 'unequal'


def sublist(list_one, list_two):
    #equal check
    if list_one == list_two:
        return EQUAL

    #empty list check
    if not list_one and list_two:
        return SUBLIST
    if not list_two and list_one:
        return SUPERLIST

    #sublist / super list
    temp_list = [] #cheat so I don't have to copy and paste code below
    if len(list_one) > len(list_two):
        temp_list = list_one
        list_one = list_two
        list_two = temp_list
        
    if len(list_one) < len(list_two):
        if list_one[0] not in list_two:
            return UNEQUAL
        elif list_two.count(list_one[0]) >= 1:
            list_holder = []
            match_index = list_two.index(list_one[0])
            
            for counter in range(list_two.count(list_one[0])):
                list_holder.append(list_two[match_index:match_index+len(list_one)])
                if list_one[0] in list_two[match_index+1:]:
                    match_index = list_two.index(list_one[0],match_index+1)
                else:
                    break
            
            for item in list_holder:
                if list_one == item:
                    if not temp_list:
                        return SUBLIST
                    return SUPERLIST
            return UNEQUAL
    return UNEQUAL

    
        
                
                
        
    
