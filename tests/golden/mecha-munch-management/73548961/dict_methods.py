"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """

    for item in items_to_add:
        try:
            current = current_cart[item]
        except:
            current = 0
        current_cart[item] = current + 1
    return current_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """

    result = {}
    for item in notes:
        try:
            current = result[item]
        except:
            current = 0
        result[item] = current + 1
    return result


def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """

    for recipe in recipe_updates:
        ideas[recipe[0]] = recipe[1]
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
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """

    results = {}
    sorted_cart = dict(sorted(cart.items(), reverse = True))
    for key in sorted_cart:
        qty = cart[key]
        aisle = aisle_mapping[key]

        results[key] = [qty, aisle[0], aisle[1]]
    return results


def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """
    
    for key in fulfillment_cart:
        store_product = store_inventory[key]
        store_qty = store_product[0]
        
        cart_product = fulfillment_cart[key]
        cart_qty = cart_product[0]

        updated_qty = store_qty - cart_qty
        if updated_qty > 0:
            store_product[0] = updated_qty
        else:
            store_product[0] = "Out of Stock"

        store_inventory[key] = store_product
    return store_inventory
        
