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
        current_cart[item] = current_cart.setdefault(item, 0) + 1
    return current_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """

    return dict.fromkeys(notes, 1)


def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """

    ideas.update(dict(recipe_updates))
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

    for cart_item in cart:
        cart_details = []
        cart[cart_item] = cart_details.append(cart.get(cart_item, 0))
        cart[cart_item] = cart_details
        if cart_item in aisle_mapping:
            cart[cart_item] = cart_details.extend(aisle_mapping.get(cart_item, []))
            cart[cart_item] = cart_details
        
    return dict(sorted(cart.items(), reverse = True))
        


def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """

    for cart_item, details in fulfillment_cart.items():
        if cart_item in store_inventory:
            if store_inventory[cart_item][0] > 0:
                calc_stock = store_inventory[cart_item][0] - details[0]
                remaining_stock = calc_stock if calc_stock > 0 else 'Out of Stock'
            else:
                remaining_stock = 'Out of Stock'
            store_inventory[cart_item] = [remaining_stock, *store_inventory.get(cart_item)[1:]]
    return store_inventory
