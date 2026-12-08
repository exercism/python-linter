"""Functions to keep track and alter inventory."""


def create_inventory(items):
    inventory = {}
    for item in items:
        if item not in inventory.keys():
            inventory[item] = 1
        else:
            inventory[item] += 1
    return inventory


def add_items(inventory, items):
    for item in items:
        if item not in inventory.keys():
            inventory[item] = 1
        else:
            inventory[item] += 1
    return inventory


def decrement_items(inventory, items):
    for item in items:
        if item in inventory.keys():
            if inventory[item] > 0:
                inventory[item] -= 1
    return inventory


def remove_item(inventory, item):
    if item in inventory.keys():
        inventory.pop(item)
    return inventory


def list_inventory(inventory):
    Nonzero = []
    for key,value in inventory.items():
        if value > 0:
            Nonzero.append((key,value))
    return Nonzero
        
