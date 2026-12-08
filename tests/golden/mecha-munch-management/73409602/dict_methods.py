"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    for item in items_to_add:
        current_cart[item] = current_cart.get(item, 0)+1
    return current_cart
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """


def read_notes(notes):
    new_dict = {}
    for i in notes:
        new_dict.setdefault(i, 1)
    return new_dict
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """


def update_recipes(ideas, recipe_updates):
    ideas|=recipe_updates
    return ideas
   
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """



def sort_entries(cart):
    sorted_cart = dict(sorted(cart.items()))
    return sorted_cart
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """

    pass


def send_to_store(cart, aisle_mapping):
    fulfillment_cart = {}
    for item in sorted(cart.keys(), reverse = True):
        fulfillment_cart[item] = [cart[item]] + aisle_mapping[item]
    return fulfillment_cart
        
    some_list.insert(0, item)
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """



def update_store_inventory(fulfillment_cart, store_inventory):
    for item, details in fulfillment_cart.items():
        ordered_qty = details[0]
        store_inventory[item][0] -= ordered_qty

        if store_inventory[item][0] <= 0:
            store_inventory[item][0] = 'Out of Stock'

    return store_inventory

        
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """

