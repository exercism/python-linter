def add_me_to_the_queue(express_queue = [], normal_queue = [], ticket_type = int, person_name = str):
    if ticket_type == 1 :
        express_queue.append(person_name)
        return express_queue
    elif ticket_type == 0 :
        normal_queue.append(person_name)
        return normal_queue
    else :
        raise ValueError("Invalid ticket type")
    
def find_my_friend(queue , friend_name):
    if friend_name in queue :
        return queue.index(friend_name)
    else :
        raise ValueError("YOUR FRIEND IS NOT IN THE QUEUE")
    
def add_me_with_my_friends(queue , index , person_name):
    queue.insert(index , person_name)
    return queue

def remove_the_mean_person(queue = [] , person_name = str):
    if person_name in queue :
        index = queue.index(person_name)
    queue.pop(index)
    return queue

def how_many_namefellows(queue = [], person_name = int):
    return queue.count(person_name)

def remove_the_last_person(queue = []):
    last_person = queue[-1]
    queue.remove(last_person)
    return last_person

def sorted_names(queue = []):
    new_queue = queue.copy()
    new_queue.sort()
    return new_queue