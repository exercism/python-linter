"""Functions to keep track and alter inventory."""


# STEP 1: Create an inventory based on a list
def create_inventory(input_list):
    """This function creates an "inventory" from an input list of items.
    Returns a dict containing each item name paired with their respective quantity."""
    items_dict = {}
    for item in input_list:
        items_dict[item] = input_list.count(item)

    return items_dict


# STEP 2: Add items from a list to an existing dictionary
def add_items(inventory_dict, item_list):
    """This function adds a list of items to the passed-in inventory"""
    temp_dict = {}

    for item in item_list:
        temp_dict[item] = item_list.count(item)

    for temp_key, temp_value in temp_dict.items():
        if temp_key in inventory_dict:
            inventory_dict[temp_key] = inventory_dict[temp_key] + temp_value
        else:
            inventory_dict.update({temp_key: temp_value})

    return inventory_dict

# STEP 3: Decrement items from the inventory
def decrement_items(inventory_dict, items_list):
    """The function should remove 1 from an item count for each time that item appears on the list
    Item counts in the inventory should not be allowed to fall below 0. If the number of times an item appears on the
    input list exceeds the count available, the quantity listed for that item should remain at 0.
    Additional requests for removing counts should be ignored once the count falls to zero.
    """
    temporary_dict = {}
    for item in items_list:
        temporary_dict[item] = items_list.count(item)

    for temp_key, temp_value in temporary_dict.items():
        if temp_key in inventory_dict:
            if inventory_dict[temp_key] < 0 or inventory_dict[temp_key] < temporary_dict[temp_key]:
                inventory_dict[temp_key] = 0
            else:
                inventory_dict[temp_key] -= temp_value

    return inventory_dict


# STEP 4: Remove an entry entirely from the inventory
def remove_item(inventory_dict, item):
    """function that removes an item and its count entirely from an inventory
    If the item is not found in the inventory, the function should return the original inventory unchanged.
    """
    if item not in inventory_dict:
        return inventory_dict.pop(item, inventory_dict)
    del inventory_dict[item]

    return inventory_dict


# STEP 5: Return the entire content of the inventory
def list_inventory(inventory_dict):
    """function that takes an inventory and returns a list of (item, quantity) tuples.
    The list should only include the available items (with a quantity greater than zero):"""
    inventory_list = []
    for key, value in inventory_dict.items():
        if value > 0:
            inventory_list.append((key, value))

    return inventory_list
