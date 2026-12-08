
def create_inventory(items):
    s = set(items)
    d ={} 
    for i in range(len(s)):
        ci = 0
    for k,i in enumerate(s):
        ck = 0
        for j in items:
            if(i == j):
                ck += 1 
        d[i] = ck

    return d

def add_items(inventory, items):
    for i in items:
        if(i in inventory):
            inventory[i] += 1
        else:
            inventory[i] = 1 
    return inventory

def decrement_items(inventory, items):
    for i in items:
        if((i in inventory) and (inventory[i] > 0)):
            inventory[i] -= 1 
    return inventory

def remove_item(inventory, item):
    if item in inventory:
        del inventory[item]
        return inventory
    return inventory
    
def list_inventory(inventory):
    l1 = [] 
    for key,value in inventory.items():
        l1.append((key,value))
    for i in l1:
        if(i[1]==0):
            l1.remove(i)
    return l1
    
    
    