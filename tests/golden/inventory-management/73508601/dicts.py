"""Functions to keep track and alter inventory."""

#1
def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """
    inventory_dict = {}
    for item in items:
        inventory_dict[item] = inventory_dict.get(item,0) + 1
    return inventory_dict
#2
def add_items(inventory, items):
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """

    updated_inventory = dict()
    for key,value in inventory.items():
        updated_inventory[key] = inventory[key]
    for item in items:
        updated_inventory[item] = updated_inventory.get(item,0) + 1
    return updated_inventory
#3
def decrement_items(inventory, items):
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """
    inventory_dict = create_inventory(items)
    #inventory_dict - { iron: 2, wood:1, diamond: 1}
    #inventory - {"iron": 3, "gold": 2}
    updated_inventory = dict()
    for item in inventory:
        updated_inventory[item] = inventory[item]
    # {iron:3, gold:2}   
    for item in inventory_dict:
        count = updated_inventory.get(item,0) - inventory_dict[item]
        if item in updated_inventory:
            if count >= 0:
                updated_inventory[item] = count
            else:
                updated_inventory[item] = 0
            
    return updated_inventory        
#4
def remove_item(inventory, item):
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed. Current inventory if item does not match.
    """
    inventory.pop(item,None)
    return inventory    

#5
def list_inventory(inventory):
    """Create a list containing only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """

    counter_list = []
    for item in inventory:
        if inventory[item] > 0:
            counter_list.append((item,inventory[item]))
    return counter_list            
