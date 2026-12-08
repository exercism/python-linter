"""Functions to manage a users shopping cart items."""


def add_item(current_cart: dict[str, int], items_to_add: iterable[str]):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """

    for item in items_to_add:
        current_cart[item] = current_cart.get(item, 0) + 1
    return current_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """

    current_cart = {}
    for item in notes:
        current_cart[item] = 1
    return current_cart



def update_recipes(ideas, recipe_updates):
    """ Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """

    ideas.update(recipe_updates)
    return ideas

def sort_entries(cart):
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """
    return dict(sorted(cart.items()))


def send_to_store(cart, aisle_mapping):
    """Combine the user's order with aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfilment dictionary ready to send to the store.
    """

    fufillment = {}
    for item in cart:
        fufillment[item] = [cart[item]] + aisle_mapping[item]
    return dict(sorted(fufillment.items(),reverse=True))


def update_store_inventory(fulfillment_cart, store_inventory):
    """ Update store inventory levels with user order.

    Parameters:
        fulfilment cart (dict): The fulfilment cart to send to store.
        store_inventory (dict): The store's available inventory.

    Returns:
        dict: The store_inventory updated.
    """

    for item, [amount, *_] in fulfillment_cart.items():
        in_inventory, *_ = store_inventory[item]
        new_amount = in_inventory - amount
        if new_amount <= 0:
            new_amount = "Out of Stock"
        store_inventory[item][0] = new_amount
    return store_inventory
            