"""Functions to keep track and alter inventory."""

def get_item_value(list_of_items, item):
    return list_of_items.count(item)


def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """
    item_dict = dict()
    for index, item in enumerate(items):
        item
        item_dict[item] = items.count(item)
    return item_dict
        


def add_items(inventory, items):
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """

    for item in set(items):
        item_val = get_item_value(items, item)
        if item in inventory:
            inventory[item] += item_val
        else:
            inventory[item] = item_val
    return inventory


def decrement_items(inventory, items):
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """

    for item in set(items):
        if item in inventory:
            item_val = get_item_value(items, item)
            inventory[item] = max(0, inventory[item] - item_val)
    return inventory


def remove_item(inventory, item):
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed. Current inventory if item does not match.
    """
    try:
        inventory.pop(item)
        
    except KeyError:
        return inventory

    return inventory

        
def list_inventory(inventory):
    """Create a list containing only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """

    inventory_list = list()
    for key in inventory:
        if inventory[key] > 0:
            new_entry = (key, inventory[key])
            inventory_list.append(new_entry)

    return inventory_list