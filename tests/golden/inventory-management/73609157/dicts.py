"""Functions to keep track and alter inventory."""


def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """
    dict_list = []
    for item in set(items): 
        item_count = items.count(item)
        dict_list += [(item, item_count)]  # Note that for the tuple to stay as tuple when being added to the list, it needs to be in a list
    return dict(dict_list)


def add_items(inventory, items):
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """
    dict_items = create_inventory(items)
    for key, value in dict_items.items(): 
        if key in inventory:
            inventory[key] = inventory[key] + value
        else:
            inventory[key] = value
    return inventory


def decrement_items(inventory, items):
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """
    decrement_dict = create_inventory(items)
    for item in decrement_dict:
        if item in inventory and inventory[item]>0:
            inventory[item] = max(inventory[item] - decrement_dict[item], 0)
            
    return inventory


def remove_item(inventory, item):
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed. Current inventory if item does not match.
    """
    inventory.pop(item, 'Unknown item')
    return inventory


def list_inventory(inventory):
    """Create a list containing only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """
    inventory_list = [] 
    for k, v in inventory.items():
        if v > 0:
            inventory_list += [(k, v)]
    return inventory_list
        
