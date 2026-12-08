"""Functions to manage a users shopping cart items."""


def add_item(current_cart: dict[str, str], items_to_add: list[str]) -> dict[str, str]:
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """

    for item in items_to_add:
        current_cart.setdefault(item, 0)

        current_cart[item] += 1
    
    return current_cart 

def read_notes(notes: list[str]) -> dict[str, int]:
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """

    cart = {}

    for item in notes:
        cart.setdefault(item, 0)
        cart[item] += 1

    return cart



def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """
    # return ideas |= recipe_updates
    ideas |= recipe_updates
    return ideas



def sort_entries(cart: dict[str, int])-> dict[str,int]:
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """

    out = sorted(cart.items())
    return out


def send_to_store(cart: dict[str, int], aisle_mapping: dict[str, list]) -> dict[str, dict[str, list]]:
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """

    sorted_cart = dict(sorted(cart.items(), reverse=True))
    sorted_aisle_mapping = dict(sorted(aisle_mapping.items(), reverse=True))
    out = {}

    for key in sorted_cart.keys():
        sorted_aisle_mapping[key].insert(0, sorted_cart[key])
        out[key] = sorted_aisle_mapping[key]
        print(f"{sorted_aisle_mapping=}")

    return out


def update_store_inventory(fulfillment_cart: dict[str, list], store_inventory: dict[str, list]) -> dict[str,list]:
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """

    for key in fulfillment_cart.keys():
        if store_inventory[key][0] > fulfillment_cart[key][0]:
            store_inventory[key][0] -= fulfillment_cart[key][0]
        else:
            store_inventory[key][0] = "Out of Stock"

    return store_inventory


