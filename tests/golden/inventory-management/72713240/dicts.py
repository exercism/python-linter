"""Functions to keep track and alter inventory."""


def create_inventory(items):
    sözlük = {}
    for item in items:
        if item in sözlük:
            sözlük[item] += 1
        else:
            sözlük[item] = 1
    return sözlük
print(create_inventory(["coal","wood","dimond"]))

def add_items(inventory, items):
   for item in items:
       if item in inventory:
           inventory[item] += 1
       else:
           inventory[item] = 1
   return inventory
print(add_items({"cool":1},["wood","iron","coal"]))
       
    
def decrement_items(inventory, items):
    for item in items:
        if item in inventory and inventory[item] > 0:
            inventory[item] -= 1
    return inventory
print(decrement_items({"coal":2,"wood":1,"diamond":2},["coal","wood","diamond"]))
    
def remove_item(inventory,item):
   if item in inventory:
           inventory.pop(item)
   return inventory
print(remove_item({"coal":2,"wood":1,"diamond":2},"coal"))
       

def list_inventory(inventory):
    sonuc = []
    for item, quantity in inventory.items():
        if quantity > 0:
            sonuc.append((item, quantity))
    return sonuc
print(list_inventory({"coal":7, "wood":11, "diamond":2, "iron":7, "silver":0}))
    