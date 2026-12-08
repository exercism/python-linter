"""Functions to manage a users shopping cart items."""
from collections import defaultdict

def add_item(current_cart, items_to_add):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """
    cart = defaultdict(lambda: 0, current_cart)
    for i in items_to_add:
        cart[i] = cart[i] + 1
    return cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """
    cart = defaultdict(lambda: 1)
    for n in notes:
        cart[n]
    return cart


def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """
    return ideas | dict(recipe_updates)


def sort_entries(cart):
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """
    s = defaultdict()
    keys = sorted(cart.keys())
    for k in keys:
        s[k] = cart[k]
    return s


def send_to_store(cart, aisle_mapping):
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """
    order = defaultdict()
    for k, i in cart.items():
        order[k] = [i] + aisle_mapping[k]
    keys = sorted(order.keys(), reverse=True)
    s = defaultdict()
    for k in keys:
        s[k] = order[k]
    return s


def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """
    keys = store_inventory.keys()
    for i, n in fulfillment_cart.items():
        if i in keys:
            store_inventory[i][0] = max(0, store_inventory[i][0] - n[0])
    for i, n in store_inventory.items():
        if n[0] == 0:
            store_inventory[i][0] = 'Out of Stock'
    return store_inventory
