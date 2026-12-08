"""Functions to keep track and alter inventory."""


def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """

    inventory = {}
    for i in items:
        inventory[i] = items.count(i)
    return inventory


def add_items(inventory, items):
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """
    my_keys = []
    for key in inventory.keys():
        my_keys.append(key)
    for i in set(items):
        if i in my_keys:
            value = items.count(i) + inventory[i]
            inventory[i] = value
            continue
        inventory[i] = items.count(i)
 
    return inventory


def decrement_items(inventory, items):
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """

    my_keys = []
    for key in inventory.keys():
        my_keys.append(key)
    for i in set(items):
        if i in my_keys:
            value = inventory[i] - items.count(i)          
            if value < 0:
                value = 0
            inventory[i] = value

 
    return inventory


def remove_item(inventory, item):
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed. Current inventory if item does not match.
    """

    inventory.pop(item, inventory)
    return inventory


def list_inventory(inventory):
    """Create a list containing only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """
    l = []
    for key, value in inventory.items():
        if value > 0:
            l.append((key,value))
    return l


print(decrement_items({"iron": 3, "gold": 2}, ["iron", "wood", "iron", "diamond"]))