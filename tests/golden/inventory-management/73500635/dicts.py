"""Functions to keep track and alter inventory."""


def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """

    inventory_dict = {}

    for i in items:
        if inventory_dict.get(i, "not found") == "not found":
            inventory_dict[i] = 1
        else:
            inventory_dict[i] += 1

    return inventory_dict

def add_items(inventory, items):
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """

    inventory_dict = inventory

    for i in items:
        if inventory_dict.get(i, "not found") == "not found":
            inventory_dict[i] = 1
        else:
            inventory_dict[i] += 1
    
    return inventory_dict     

def decrement_items(inventory, items):
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """

    inventory_dict = inventory

    for i in items:
        if inventory_dict.get(i, "not found") == "not found":
            continue
        else:
            if inventory_dict[i] == 0:
                continue
            else:
                inventory_dict[i] -= 1
    
    return inventory_dict   

def remove_item(inventory, item):
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed. Current inventory if item does not match.
    """

    inventory_dict = inventory

    if inventory_dict.get(item, "not found") != "not found":
        inventory_dict.pop(item)

    return inventory_dict 

def list_inventory(inventory):
    """Create a list containing only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """
    inventory_list= []
    inv_lis = ()

    i = 0

    for x, y in inventory.items():
        if y != 0:
            inv_lis = x, y
            inventory_list.append(inv_lis)
            i += 1

    return inventory_list