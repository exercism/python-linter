from collections import deque

def is_paired(input_string):
    queue = deque([])
    for ch in input_string:
        if ch in "[{(":
            queue.append(ch)
        elif ch == "]" and (not len(queue) or queue.pop() != "["):
            return False
        elif ch == "}" and (not len(queue) or queue.pop() != "{"):
            return False
        elif ch == ")" and (not len(queue) or queue.pop() != "("):
            return False

    return len(queue) == 0
            
            
