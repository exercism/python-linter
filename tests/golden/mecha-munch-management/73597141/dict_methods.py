"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """
    for i in range(0, len(items_to_add)):
        item = items_to_add[i]
        if current_cart.get(item, "Absent") == "Absent":
            current_cart.setdefault(item, 1)
        else:
            current_cart[item] += 1
    return current_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """
    current_cart = {}
    for i in range(0, len(notes)):
        item = notes[i]
        if current_cart.get(item, "Absent") == "Absent":
            current_cart.setdefault(item, 1)
        else:
            current_cart[item] += 1
    return current_cart
    

def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """
    for i in range(0, len(recipe_updates)):
        recipe = recipe_updates[i]
        product = recipe[0]
        ingredients = recipe[1]
        if ideas.get(product, "Absent") == "Absent":
            ideas.setdefault(product, ingredients)
        else:
            ideas[product] = ingredients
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
    fulfillment = {}
    for key in cart:
        quantity = cart[key]
        location_fridge = aisle_mapping[key]
        location_fridge.insert(0, quantity)
        fulfillment.setdefault(key, location_fridge)
    return dict(sorted(fulfillment.items(), reverse = True))


def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """
    new_store_inventory = {}
    for key in store_inventory:
        if fulfillment_cart.get(key, "Absent") == "Absent":
            new_store_inventory.setdefault(key, store_inventory[key])
            continue
        quantity_location_fridge = fulfillment_cart[key]
        quantity = quantity_location_fridge[0]
        quantity_location_fridge_store = store_inventory[key]
        quantity_store = quantity_location_fridge_store[0]
        location = quantity_location_fridge_store[1]
        fridge = quantity_location_fridge_store[2]
        new_quantity = quantity_store - quantity
        if new_quantity <= 0:
            new_quantity = 'Out of Stock'
        new_quantity_location_fridge = [new_quantity, location, fridge]
        new_store_inventory.setdefault(key, new_quantity_location_fridge)
    return new_store_inventory
